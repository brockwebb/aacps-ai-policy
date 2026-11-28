# AP-09: the recall block is written once seldon SEL-060 is on seldon main (AP-08 again, after its answer merges)

**Status:** proposed
**Author:** the factory coordinator, OODA-026 (factory `cc_tasks/2026-11-28_OODA-026_the_coordinators_check_in_found_7_changes_that_need_judgment.md`), 2026-11-28. This re-files AP-08 (55ab8037). AP-08 ran before its answer merged, stopped at its step 0 as written, and was then completed by the dispatcher with nothing applied.
**After:** seldon:4bf74fa6
**Spend:** est. 0.05M tokens. Basis: AP-08's own estimate; one convergent command and one commit; no model calls of its own.
**Network:** none beyond git.
**Framework layer served (DN-005 §5 rule 1):** none (machine infrastructure).
**Parts:** A 1.00.

## Why this exists

`seldon cc return` filed AP-08 from SEL-060's worktree, before SEL-060 merged, and wrote `**After:** none`. AP-08
launched at 01:15Z on 2026-11-28. Its step 0 found `def recall_step` absent from seldon main, and the session stopped
and said so (AP-08 RESULT). The dispatcher then merged and completed AP-08 anyway, because its only check was that the
RESULT exists. The `recall:` block was never written. This task waits on SEL-060 itself (`**After:** seldon:4bf74fa6`),
so it launches only once SEL-060 is completed. The return generator's defect is filed in seldon by the same OODA.

## Part A: apply it

Read seldon `cc_tasks/2026-11-27_SEL-060_recall_is_measured_and_a_session_starts_with_what_the_record_says_about_the_files_it_will_touch_RESULT.md`
in full first, especially its "For aacps-ai-policy" and "For factory" sections.

0. Check that SEL-060 is on seldon main: `grep -q 'def recall_step' /Users/brock/GitHub/seldon/seldon/core/project_new.py`. If the
   check fails, stop, write the RESULT saying "SEL-060 not merged", and pull the andon (`seldon dispatch stop`). Do not
   run `seldon dispatch part-complete`.
1. From this session's checkout (its worktree; seldon SEL-057 made `project new` right there), run
   `seldon project new .`. If any step other than `recall` says `changed`, report it.
2. Confirm it: `python -c "import yaml; from seldon.core import recall as R; print(R.settings(yaml.safe_load(open('seldon.yaml')), '.').selection['mode'])"`
   prints `touch`.
3. Commit on the task branch through the hooks; the dispatcher merges. In the RESULT, say what was applied and what was not, and quote step 2's output.

Acceptance:
- `check: grep -q 'def recall_step' /Users/brock/GitHub/seldon/seldon/core/project_new.py` passes.
- `check: grep -q '^recall:' seldon.yaml` passes.
- `check: test -f cc_tasks/2026-11-28_AP-09_the_recall_block_is_written_once_seldon_sel_060_is_on_seldon_main_RESULT.md` passes.
