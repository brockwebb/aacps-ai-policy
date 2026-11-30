# AP-12: one return now closes every filing its task answers

**Status:** proposed
**Author:** `seldon cc return`, 2026-11-30, for seldon SEL-074 (247c3b91), which answered seldon:d1a92cfa (AD-036-R16).
**Returns:** seldon:247c3b91-80fe-43e4-a2cb-9ef0229eaa75 (SEL-074)
**After:** none
**Spend:** est. 0.0M tokens. Basis: completed at filing; nothing to run.
**Network:** none beyond git.
**Framework layer served (DN-005 §5 rule 1):** none (machine infrastructure).
**Parts:** A 1.00.
**Nothing to build:** seldon built the option aacps asked for first, and `380fd425` was already closed by AP-11 against AP-10's return.

seldon:d1a92cfa (d1a92cfa) was filed into seldon; seldon task SEL-074 (247c3b91) answered it. This task is that answer's return, filed by the answering task rather than pasted by hand (AD-036-R16).

## What landed, and where

- The answering task: `seldon/cc_tasks/2026-11-29_SEL-074_five_open_filings_are_answered_a_return_that_answers_two_the_held_ring_the_dashboards_other_protected_paths_and_fc26.md`.
- Its RESULT: `seldon/cc_tasks/2026-11-29_SEL-074_five_open_filings_are_answered_a_return_that_answers_two_the_held_ring_the_dashboards_other_protected_paths_and_fc26_RESULT.md`. Read it in full before starting.
- The commit: seldon@deea5582fbf1efe2021d56961cade325bc7f5f8b (on branch worktree-proud-imagining-lake, which the dispatcher merges to main).

## What aacps-ai-policy does with it

aacps-ai-policy's filing `d1a92cfa` (a task that answers two filings can return and close only one) is answered with
its option 1. `**Answers:**` takes a list of filings with one consumer, and `seldon cc return --answers` repeats and
adds to the header. One return names and closes every filing its task answers, including one named after the return
was filed, and no second return is written (seldon AD-036-R36, AD-036 ADDENDUM 19; R16 and R18 amended). How
`380fd425` gets closed: it already was. AP-11 closed it on 2026-11-30T00:01:45Z (commit `5a20287`) against AP-10's
return `factory:37fa0047`. SEL-074 re-ran AP-10's return naming both filings, and it confirmed both `completed` and
changed nothing. A future task that answers two aacps filings with one consumer names both in its `**Answers:**`
header, and the dispatcher's finish closes both.
