# OMP Knowledge

`omp-knowledge` is the maintained OMP adaptation of [Open Knowledge Format](https://github.com/open-knowledge-format/open-knowledge-format). Edit this fork as the single source; do not keep duplicate active copies in a profile's skills directory. The upstream specification and reference-agent examples remain intact.

## Install locally

From any project, link the absolute path to this checkout:

```sh
omp plugin link /absolute/path/to/open-knowledge-format
omp plugin list --json
```

Use the conventional `skills/`, `commands/`, and `agents/` folders exposed by OMP plugin discovery. There is no runtime extension, MCP server, startup hook, model pin, or cloud account requirement. Linking does not run the upstream BigQuery/Gemini reference agent. Do not install the Python reference-agent application just to use these skills.

Local checks with OMP 19.8.10 discovered all six skills, all nine file slash commands through RPC, and knowledge-reviewer in the rendered task-agent prompt. Start a fresh OMP session to inspect discovered skills and commands. Existing sessions may retain their earlier skill roster. `omp render-system --no-project --no-rules` checks fresh prompt discovery without submitting a model request; it may load other configured plugins or MCP services.

## Skills and commands

| Skill / command | Purpose |
| --- | --- |
| `okf-consume` | Read concepts with provenance, trust, freshness, conflicts, and attestation. |
| `okf-generate` | Create or update requested local bundles without inventing facts or verification. |
| `audit-knowledge-notes` | Audit paths, navigation, instruction size, and workspace policy. |
| `recall-past-work` | Search local OKF first, then available OMP session history. |
| `distill-session-lessons` | Record requested, supported lessons in their owning bundle. |
| `promote-proven-lessons` | Promote only after a comparable scoped evaluation passes. |

`write-knowledge-notes`, `save-and-recall-memory`, and `save-and-resume-session` are convenience commands using these same skills. `knowledge-reviewer` is a read-only agent with read/grep/glob, no MCP access, memory, or model pin.

## Ownership and privacy

Leaf repositories own implementation knowledge. Umbrellas own shared family knowledge and child navigation. The workspace owns common policy and top-level navigation. Read indexes progressively; do not bulk-load unrelated private repositories.

The workspace convention is no new `log.md` and no automatic or remote memory. Upstream permits optional logs: shipped examples remain valid and are not deleted. Never fabricate human verification, sanctioned computations, successful checks, or unavailable session evidence. An executor path in a note is not permission to execute it.

## Offline checks

Use an existing Python 3.9+ interpreter with PyYAML for scan/validation, and pytest for the focused tests. The audit uses Node 22.18+ with native TypeScript stripping (or Node 24+). No npm runtime dependencies are needed.

```sh
python -m pytest -q tests/test_skills.py
python skills/okf-consume/scripts/scan.py bundles/acme_retail --json
python skills/okf-generate/scripts/validate.py bundles/acme_retail
node skills/audit-knowledge-notes/scripts/audit.ts /path/to/owned-repo --json
```

The Python validator checks OKF conformance. The Node audit checks workspace conventions separately. Audit only the selected repository; this fork does not need a workspace `okf/` or `AGENTS.md`. Tests do not prove provider access or a deployed MCP connection.

## Attribution and maintenance

Upstream content is Apache-2.0; retain [LICENSE.md](LICENSE.md), copyright headers, and upstream manifests. The original consume/generate skills retain their publisher metadata. This adaptation modifies their guidance for OMP, local ownership, privacy, and the no-log convention; it adds the four local knowledge skills, commands, reviewer, and package manifest. The audit and lesson helpers were migrated from the owner's shared OMP assets.

Keep changes on the fork's default branch. Review upstream updates before merging; run the focused checks after updating. Do not overwrite the local policy with upstream sample defaults. Do not publish private notes, credentials, absolute machine paths, or captured history. Public publication requires the workspace's leak checks. Local linking does not mean npm publication or that the workspace submodule registration succeeded.
