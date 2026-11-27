# AP-05: seldon project new writes the prior-art block and the SE projections now that SEL-057 is on seldon's main

**Status:** proposed
**Author:** factory coordinator, OODA-015 (factory task 3981a5ff), 2026-11-27.
**Repo:** aacps-ai-policy. L4: commit on the task branch; the dispatcher merges.
**After:** none
**Model:** primary
**Spend:** est. 0.2M tokens. Basis: AP-04 applied the inbox half of the same return and stopped at its gate; this is
the other half, one command run and two comment edits, with no model calls of its own.
**Network:** none beyond git.
**Framework layer served (DN-005 §5 rule 1):** none (machine infrastructure).
**Parts:** A 1.00.
**Premises:**
- premise: aacps-ai-policy's seldon sessions grant for this allowance week is not spent (FAC-30, F-045) | check: /opt/anaconda3/bin/python /Users/brock/GitHub/factory/scripts/cost_manager.py status --project aacps-ai-policy --unit seldon_sessions --stop-only | at: launch

## Why this task exists

AP-04 (`cc_tasks/2026-11-27_AP-04_seldon_project_new_is_right_in_a_dispatched_worktree_and_commands_writ.md`, task
60d60ed3) applied seldon SEL-057's return. Its step 0 found SEL-057 not yet merged, so it applied only the
`corpus/inbox` link fix and stopped, as the return told it to ("waiting on seldon SEL-057's merge"). Its RESULT ends:
"When seldon's dispatcher merges SEL-057, re-run this task's steps 0 to 2." At 2026-11-27T17:25Z the factory
coordinator read seldon's primary checkout: `seldon/core/project_new.py` holds `def prior_art_step` (line 367) and
`def projections_step` (line 461), and SEL-057's RESULT is on seldon's main. This task runs AP-04's steps 0 to 2.

Read first, in full: AP-04's task file and its RESULT, and seldon's
`cc_tasks/2026-11-27_SEL-057_seldon_project_new_is_right_in_a_dispatched_worktree_and_commands_write_the_prior_art_block_and_the_projections_RESULT.md`
(sections "For aacps-ai-policy" and "What aacps does, after seldon's merge").

## Part A: run the command, then correct the two comments

1. Step 0, the gate, first: `grep -q 'def projections_step' "$SELDON_PRIMARY_CHECKOUT/../seldon/seldon/core/project_new.py"`.
   If it exits non-zero, stop, write the RESULT saying so, and change nothing else.
2. With Neo4j running, in this worktree: `seldon project new .`. Expected, per SEL-057: `projections  changed
   seldon.yaml + docs/se/strs.md + docs/se/syrs.md + docs/se/icd.md + docs/se/rtm.md`; every other step `ok` or
   `skipped` (plist and enable are `skipped` in a linked worktree; aacps's job is already loaded); exit 0; the
   command commits what it wrote. If it refuses anything, record the output verbatim in the RESULT and file it to
   seldon (`**Kind:** filing`) rather than writing the value by hand (F-002).
3. In `seldon.yaml`, remove or rewrite the two comment sentences SEL-057's RESULT names as no longer true: the
   AP-03 note over `decisions.repository` ("`seldon project new` wrote `repository: cozy-inventing-diffie` ...") and
   the note over `prior_art:` ("No seldon command writes the block ..."). Change no key.
4. Confirm the worktree link AP-04 enabled: in this worktree, `test -L corpus/inbox` (the dispatcher links it now
   that `corpus/inbox` is untracked). Then `squiddy manifest validate` for the graph, as AP-03 ran it. Record both
   results. If the link is missing, say so in the RESULT; do not create it by hand.
5. Run the tests: `python -m pytest tests/ -q`.

Not this task's: authoring requirements (`seldon req add`). They are the operator's needs (SEL-057, step 3); the
projections render with 0 requirements.

Acceptance:
- `check: test -f docs/se/strs.md` passes.
- `check: test -f docs/se/rtm.md` passes.
- `check: sh -c "grep -q 'projections:' seldon.yaml"` passes.
- `check: test -f cc_tasks/2026-11-27_AP-05_seldon_project_new_writes_the_prior_art_block_and_the_se_projections_now_that_sel_057_is_on_seldons_main_RESULT.md` passes.
