# Lesson evaluation thresholds

Use a reproducible baseline and a with-lesson arm under the same inputs,
scoring rubric and environment. These are local acceptance criteria, not a
promise of any tool's output schema.

| Check | Default | Why |
| --- | --- | --- |
| With-lesson score | at least 0.8 on a defined 0–1 scale | The draft must succeed reliably. |
| Baseline improvement | at least +0.10 | The lesson must add value over existing instructions. |
| Both arms complete | required | One arm alone does not demonstrate improvement. |
| No failed or skipped cases | required | Missing results are missing evidence. |
| Repeated model-scored cases | at least 3 per arm, when authorized | One model response is weak evidence. |
| Deterministic cases | outcome must reproduce | A score must reflect the requested behavior. |

Use each lesson's own cases, not an unrelated suite average. Record changed
thresholds and their rationale in the existing local decision note when one
is requested. Never weaken graders to promote a candidate. An unavailable
runner, prohibited provider call or incomplete result leaves it unverified.
