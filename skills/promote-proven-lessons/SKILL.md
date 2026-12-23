---
name: promote-proven-lessons
description: Triage requested local lessons and promote a skill or OKF note only when a scoped evaluation demonstrates improvement over a baseline.
license: Apache-2.0
metadata:
  version: "0.1.0"
  publisher: chirag127
---

# Promote proven lessons

Run only on an explicit request to evaluate or promote selected lessons.
Use local evidence, not automatic capture or a plugin-specific model runner.
This skill does not enable autonomous memory, schedule jobs, call providers
or MCP servers, or install tooling.

## Triage

Read the user-selected lesson or local session evidence. Search
[recall-past-work](../recall-past-work/SKILL.md) for existing coverage.
Drop one-off guesses, absorb duplicates, and retain durable candidates.
Do not create a background candidate collector.

## Draft and evaluate

1. Identify an existing skill or OKF note to improve and the concrete
   consumer-visible outcome it should change. Resolve the owning tier with
   [local ownership](../okf-generate/references/local-ownership.md), read
   its existing instructions and index, and use
   [okf-generate](../okf-generate/SKILL.md) for OKF edits. Keep a candidate
   out of active instructions until its evaluation passes; do not add
   `AGENTS.md` or a workspace bundle inside a third-party checkout.
2. Define a reproducible baseline and a with-lesson case with the same
   inputs and grading rubric. Prefer deterministic local checks.
3. Run only the scoped local evaluation the repository actually supplies.
   OMP judge helpers may invoke a model provider; they are not offline
   graders. Do not call them under this local-only procedure. Report an
   evaluation requiring unavailable or provider-backed judgment as unverified,
   rather than inventing an API or substituting a fabricated result.
4. Require complete comparable evidence and improvement. See
   [thresholds](references/thresholds.md). Missing coverage is not a pass.
5. Promote only after a pass. Keep a failed or untested candidate out of
   active instructions and report the baseline, with-lesson evidence,
   verdict, and limitations. Record a decision only in an existing
   requested local note, with source references and matching footnotes;
   preserve unknown fields and trust history. An evaluation pass is not
   human verification or computation attestation. Never create or append
   to `log.md`, and never add `@` imports to `AGENTS.md`.

If an evaluation requires unavailable or prohibited resources, report the
promotion as unverified and do not promote it. Preserve the existing lesson
rather than weakening a grader or its acceptance threshold. There is no
automatic learning loop or background candidate collector.
