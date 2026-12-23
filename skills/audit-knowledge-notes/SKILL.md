---
name: audit-knowledge-notes
description: Audit a repo's OKF bundle and agent instruction files for stale paths, broken links, big modules, unindexed notes, log.md files and long skill descriptions.
license: Apache-2.0
metadata:
  version: "0.1.0"
  publisher: chirag127
---

# OKF audit

Run the bundled checker for a requested local workspace audit. Only repair
findings when the user asked for repairs; a read-only audit makes no edits.
It uses Node's native TypeScript stripping (Node 22.18+ or 23.6+, including
Node 24) and has no npm dependencies. It makes no network calls.

This is a **workspace-policy audit**, not the OKF conformance validator.
Use [okf-generate](../okf-generate/SKILL.md) for specification validation.
The workspace disallows new logs and keeps instructions lean; upstream
OKF permits optional `log.md`. Preserved upstream samples are not invalid
merely because they include one.

## Run

Resolve `scripts/audit.ts` from the directory containing this `SKILL.md`:

```bash
node "<skill-dir>/scripts/audit.ts" "<repo-root>"
```

Use the explicitly requested owning repo, umbrella, or hub, following
[local ownership](../okf-generate/references/local-ownership.md). Read its
existing `AGENTS.md` and `okf/index.md`; do not crawl unrelated private
repos or add bundles or instruction files inside third-party checkouts.
Missing checkouts are gaps, not invitations to invent notes. Do not audit
this plugin checkout as though it needed a workspace `okf/` directory.

Useful options:

- `--json` prints the result as JSON.
- `--strict` exits 1 on warnings too. Use it in CI.
- `--okf-dir <dir>` sets the bundle folder. The default is `okf`.
- `--max-module-kb <n>` sets the module size limit. The default is 7.
- `--max-description <n>` sets the skill description limit. The default is 300.
- `--ignore <path>` skips a folder, such as a vendored checkout.
- `--today <YYYY-MM-DD>` fixes the date for `stale_after` checks.

Exit codes: 0 clean, 1 errors (or warnings with `--strict`), 2 usage error.

## What it checks

| Rule | Severity | Finding |
| --- | --- | --- |
| `missing-okf-index` | ERROR | No `okf/index.md` |
| `missing-import` | ERROR | An existing `@path` import in a recognized instruction file points nowhere; legacy filenames are detected, not endorsed |
| `skill-listing-truncated` | ERROR | Description plus `when_to_use` is over 1,536 characters |
| `stale-path` | WARN | An inline code path does not exist |
| `broken-link` | WARN | A local Markdown link points nowhere |
| `module-size` | WARN | An instruction file or imported module is over 7 KB |
| `agents-length` | WARN | `AGENTS.md` or `CLAUDE.md` is over 300 lines |
| `unindexed-note` | WARN | A bundle note is not linked from any `index.md` |
| `index-frontmatter` | WARN | Root index lacks `okf_version: "0.3"`, title or description |
| `subindex-frontmatter` | WARN | A subfolder `index.md` has frontmatter |
| `log-file` | WARN | A `log.md` exists in the workspace bundle; a policy finding, not an OKF conformance failure |
| `stale-after` | WARN | `stale_after` has passed or is not a date |
| `bad-status` | WARN | `status` is not stable, draft or deprecated |
| `deprecated-without-successor` | WARN | Deprecated note without `superseded_by` |
| `source-footnote` | WARN | A source has no id or no `[^id]` footnote |
| `skill-description-length` | WARN | Skill description over 300 characters |
| `skill-frontmatter` | WARN or INFO | Skill has no frontmatter, description or name |
| `not-a-concept` | INFO | Bundle note without a `type` |
| `missing-description` | INFO | Concept without a description |

It skips `node_modules`, `.git`, build output and eval results.
Paths inside fenced code blocks are not checked.

## Fix

1. Address ERRORs before WARNs, within the requested repair scope. Keep
   conformance failures separate from workspace-policy findings.
2. For a stale path, find the intended target with available native glob
   and grep tools. Update it only from evidence; report missing targets.
3. Split long detail into the owning bundle's existing topical notes.
   Keep `AGENTS.md` as the only instruction filename, under 7 KB and
   300 lines, with no `@` imports. Use ordinary links for on-demand reading.
4. Link each unindexed concept from the nearest `index.md`; keep root
   metadata and omit frontmatter in nested indexes.
5. Never create or append to a log. Migrate an existing workspace log only
   when that migration is explicitly in scope: preserve supported facts,
   citations, and trust history in their owning notes before removing it.
   Leave unrelated logs and preserved upstream examples alone.
6. For expired `stale_after`, check readable local source evidence. Do not
   move the date merely to silence a finding; retain the warning when the
   source is unavailable or no supported review cycle exists.
7. Keep skill descriptions under 300 characters, leading with the task
   and trigger. Preserve unknown metadata and human-written content.
8. After requested repairs, run one focused audit of the affected scope
   and report remaining findings. A policy warning need not be erased
   when doing so would violate ownership, provenance, or preservation.

Use [okf-generate](../okf-generate/SKILL.md) when a requested fix needs a new or rewritten note.
