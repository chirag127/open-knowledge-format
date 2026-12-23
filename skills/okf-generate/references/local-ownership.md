# Local ownership and workspace policy

These are the maintained fork's local workspace conventions, not additional
OKF v0.3 conformance requirements. The bundled [specification](../../../SPEC.md)
remains authoritative for format, trust, provenance, and attestation.

## Select the smallest owner

| Tier | Owns | Does not own |
| --- | --- | --- |
| Leaf repo | Its architecture, APIs, commands, decisions, and repo-specific lessons in its `okf/` bundle | Sibling internals or workspace-wide rules |
| Umbrella repo | Cross-child architecture, shared components, workflows, and navigation to child bundles | A duplicate of each child's internal documentation |
| Workspace hub | Cross-umbrella policy, common tooling, global safety rules, and top-level navigation | Single-repo implementation detail |

Use the scope explicitly requested by the user and the existing repository
layout; never assume a home directory, drive letter, or private repo path.
Read the selected owner's existing `AGENTS.md` and `okf/index.md`, then open
only the relevant concepts. For an explicitly selected bundle elsewhere,
read its own root `index.md`. Report missing or uninitialized checkouts.
Do not broaden a task into an unrelated private-repository sweep.

Third-party forks and external checkouts do not receive workspace `okf/`
or `AGENTS.md` files. Put requested workspace notes about them in the owning
umbrella or hub. Their preserved upstream bundles are reference material,
not invitations to rewrite sample data as personal memory.

## Keep one source of truth

Search existing concepts before writing. Extend the owning note instead of
copying it into another tier. Umbrellas and hubs provide navigation, not
replicas. Each separately selected bundle keeps its own root and concept
IDs; identify the bundle as well as the concept when ambiguity is possible.

Cross-tier pointers are external to a bundle under the specification's path
rules. Do not follow escaping local paths or symlinks. When the task covers
another owner, select its known root independently and apply its boundaries.
Never reinterpret `/` as a filesystem root in OKF path fields.

Keep `AGENTS.md` as the only instruction filename, with short always-loaded
hard rules, no `@` imports, and under 7 KB and 300 lines. Put detailed rules
in the owning bundle's existing topical notes (for example `okf/rules/` when
that is the repository's convention). Use ordinary links for progressive
reading, not imports that load every note into every session.

## Write only when requested

Explicit requests authorize local notes, distillation, or evaluation within
their stated scope. They do not authorize automatic memory, capture hooks,
background jobs, remote memory, provider calls, MCP calls, installation, or
publication. Existing native OMP tools are sufficient; unavailable helpers
are reported rather than replaced with speculative APIs.

Never store secrets, raw transcripts, temporary task status, or unsupported
claims. Preserve unknown fields, human-written text, source citations, and
verification history. A lesson or an evaluation result is not a human
verification event or a computation attestation.

## No workspace logs

Do not create or append to `log.md`. Edit concepts in place and let Git hold
history; update indexes when their contents change. Upstream OKF permits
optional logs, so a retained sample or legacy log is not inherently an OKF
conformance failure. Do not delete unrelated logs. A requested workspace-log
migration must first preserve supported facts, provenance, and trust history
in their owning notes.

Use the Python validator for **OKF conformance** and the Node audit for
**workspace policy**. Report them separately. A policy warning must not lead
to fabricated review dates, unauthorized deletion, or weakened trust rules.
