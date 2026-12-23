"""Root-index containment tests for the standalone OKF skill CLIs."""

from __future__ import annotations

import json
import os
import runpy
import subprocess
from pathlib import Path

import pytest

REPO = Path(__file__).resolve().parent.parent
SCRIPTS = [
    REPO / "skills" / "okf-consume" / "scripts" / "scan.py",
    REPO / "skills" / "okf-generate" / "scripts" / "validate.py",
]
EXTERNAL_TITLE = "External private index title"
EXTERNAL_VERSION = "987.654"
INDEX_TEXT = '---\nokf_version: "0.3"\ntitle: Local bundle\n---\n'
EXTERNAL_TEXT = (
    f'---\nokf_version: "{EXTERNAL_VERSION}"\ntitle: {EXTERNAL_TITLE}\n---\n'
)


@pytest.fixture(params=SCRIPTS, ids=lambda path: path.stem)
def tool(request):
    return request.param.stem, runpy.run_path(str(request.param))


def _junction(link: Path, target: Path) -> None:
    if os.name == "nt":
        result = subprocess.run(
            ["cmd", "/c", "mklink", "/J", str(link), str(target)],
            capture_output=True, text=True, check=False,
        )
        assert result.returncode == 0, result.stdout + result.stderr
    else:
        link.symlink_to(target, target_is_directory=True)
    assert link.resolve() == target.resolve()


def _file_symlink(link: Path, target: Path) -> None:
    try:
        link.symlink_to(target)
    except OSError as exc:
        if os.name == "nt" and exc.winerror == 1314:
            pytest.skip("Real file symlink coverage unavailable: Windows privilege 1314")
        raise


def _run(tool, root: Path, capsys):
    name, namespace = tool
    status = namespace["main"]([str(root), "--json"])
    captured = capsys.readouterr()
    return name, status, json.loads(captured.out), captured.out + captured.err


def _assert_unavailable(result) -> None:
    name, status, output, text = result
    assert EXTERNAL_TITLE not in text
    assert EXTERNAL_VERSION not in text
    assert output["okf_version"] is None
    if name == "scan":
        assert status == 0
        assert output["bundle"]["title"] is None
        assert "index.md" in text and "outside" in text
    else:
        assert status == 1
        assert any(
            finding["path"] == "index.md"
            and finding["level"] == "error"
            and "outside" in finding["message"]
            for finding in output["findings"]
        )


def _assert_available(result) -> None:
    name, status, output, _ = result
    assert status == 0
    assert output["okf_version"] == "0.3"
    if name == "scan":
        assert output["bundle"]["title"] == "Local bundle"
    else:
        assert output["errors"] == 0


def _emulate_file_symlink(monkeypatch, link: Path, target: Path) -> list[Path]:
    """Model only the file-link primitive; target resolution uses the real FS.

    Kept separate from real-link integration tests so missing Windows privileges
    cannot be mistaken for real file-symlink coverage.
    """
    link.touch()
    resolve = Path.resolve
    read_text = Path.read_text
    reads = []

    def resolve_link(path, *args, **kwargs):
        return resolve(target if path == link else path, *args, **kwargs)

    def read_link(path, *args, **kwargs):
        if path == link:
            reads.append(path)
            path = target
        return read_text(path, *args, **kwargs)

    monkeypatch.setattr(Path, "resolve", resolve_link)
    monkeypatch.setattr(Path, "read_text", read_link)
    return reads


@pytest.mark.parametrize("indirect", [False, True], ids=["direct", "via-junction"])
def test_simulated_external_index_is_not_read(tool, tmp_path, monkeypatch, capsys, indirect):
    root = tmp_path / "bundle"
    root.mkdir()
    outside = tmp_path / "outside"
    outside.mkdir()
    (outside / "index.md").write_text(EXTERNAL_TEXT, encoding="utf-8")
    target = outside / "index.md"
    if indirect:
        junction = root / ".external"
        _junction(junction, outside)
        target = junction / "index.md"
    reads = _emulate_file_symlink(monkeypatch, root / "index.md", target)

    result = _run(tool, root, capsys)

    _assert_unavailable(result)
    assert reads == [], "root index was read before containment was enforced"


def test_simulated_internal_index_through_junction_is_read(tool, tmp_path, monkeypatch, capsys):
    root = tmp_path / "bundle"
    root.mkdir()
    metadata = root / ".metadata"
    metadata.mkdir()
    (metadata / "index.md").write_text(INDEX_TEXT, encoding="utf-8")
    junction = root / ".alias"
    _junction(junction, metadata)
    _emulate_file_symlink(monkeypatch, root / "index.md", junction / "index.md")

    _assert_available(_run(tool, root, capsys))


@pytest.mark.parametrize("layout", ["external", "indirect-external", "internal"])
def test_real_index_file_symlinks(tool, tmp_path, capsys, layout):
    root = tmp_path / "bundle"
    root.mkdir()
    internal = layout == "internal"
    target_dir = root / ".metadata" if internal else tmp_path / "outside"
    target_dir.mkdir()
    target = target_dir / "index.md"
    target.write_text(INDEX_TEXT if internal else EXTERNAL_TEXT, encoding="utf-8")
    if layout == "indirect-external":
        junction = root / ".external"
        _junction(junction, target_dir)
        target = junction / "index.md"
    _file_symlink(root / "index.md", target)

    result = _run(tool, root, capsys)

    if internal:
        _assert_available(result)
    else:
        _assert_unavailable(result)


def test_ordinary_root_index_is_read(tool, tmp_path, capsys):
    (tmp_path / "index.md").write_text(INDEX_TEXT, encoding="utf-8")

    _assert_available(_run(tool, tmp_path, capsys))
