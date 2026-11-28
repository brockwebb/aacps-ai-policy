# AP-08: recall is measured, and a session starts with what the record says about the files it will touch

**Status:** proposed
**Author:** `seldon cc return`, 2026-11-28, for seldon SEL-060 (4bf74fa6), which answered aacps-ai-policy:AP-03 (AD-036-R16).
**Returns:** seldon:4bf74fa6-8b25-4c45-8fa4-c74ff76fb5b2 (SEL-060)
**After:** none
**Spend:** est. 0.05M tokens. Basis: one convergent command and one commit; no model calls of its own.
**Network:** none beyond git.
**Framework layer served (DN-005 §5 rule 1):** none (machine infrastructure).
**Parts:** A 1.00.

aacps-ai-policy:AP-03 (1cc5fcf6) was filed into seldon; seldon task SEL-060 (4bf74fa6) answered it. This task is that answer's return, filed by the answering task rather than pasted by hand (AD-036-R16).

## What landed, and where

- The answering task: `seldon/cc_tasks/2026-11-27_SEL-060_recall_is_measured_and_a_session_starts_with_what_the_record_says_about_the_files_it_will_touch.md`.
- Its RESULT: `seldon/cc_tasks/2026-11-27_SEL-060_recall_is_measured_and_a_session_starts_with_what_the_record_says_about_the_files_it_will_touch_RESULT.md`. Read it in full before starting.
- The commit: seldon@0de8ea7ee1790130d8ee4f943e0028305fa8ce8c (on branch worktree-lively-weaving-cascade, which the dispatcher merges to main).

## What aacps-ai-policy does with it

This return answers seldon SEL-060, and AP-03 is named only so it can be filed: nothing was filed into seldon. AP-03
brought this project to the factory's spec with `seldon project new`. That command now also writes the `recall:`
block, which aacps lacks: its 5 dispatched sessions got no recall hits.

0. Check that SEL-060 is on seldon main: `grep -q 'def recall_step' ../seldon/seldon/core/project_new.py`. If the
   check fails, stop and report "SEL-060 not merged".
1. From the primary checkout, run `seldon project new .`. If any step other than `recall` says `changed`, report it.
2. Confirm it: the step 2 command in factory's section prints `touch`.
3. Commit through the hooks.

## Part A: apply it

Acceptance:
- `check: test -f cc_tasks/2026-11-28_AP-08_recall_is_measured_and_a_session_starts_with_what_the_record_says_abou_RESULT.md` (the RESULT says what was applied, and what was not)
