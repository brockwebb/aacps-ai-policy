# AP-04: seldon project new is right in a dispatched worktree, and commands write the prior-art block and the projections

**Status:** proposed
**Author:** `seldon cc return`, 2026-11-27, for seldon SEL-057 (6332f067), which answered seldon:b0966092 (AD-036-R16).
**Returns:** seldon:6332f067-2102-4d72-8bce-18659797fd3f (SEL-057)
**After:** none
**Spend:** est. 0.1M tokens. Basis: applying a change another repository landed; no model calls of its own.
**Network:** none beyond git.
**Framework layer served (DN-005 §5 rule 1):** none (machine infrastructure).
**Parts:** A 1.00.

seldon:b0966092 (b0966092) was filed into seldon; seldon task SEL-057 (6332f067) answered it. This task is that answer's return, filed by the answering task rather than pasted by hand (AD-036-R16).

## What landed, and where

- The answering task: `seldon/cc_tasks/2026-11-27_SEL-057_seldon_project_new_is_right_in_a_dispatched_worktree_and_commands_write_the_prior_art_block_and_the_projections.md`.
- Its RESULT: `seldon/cc_tasks/2026-11-27_SEL-057_seldon_project_new_is_right_in_a_dispatched_worktree_and_commands_write_the_prior_art_block_and_the_projections_RESULT.md`. Read it in full before starting.
- The commit: seldon@a1d0e8135f348579ec18b72f41002562b7fbe308 (on branch worktree-majestic-meandering-newt, which the dispatcher merges to main).

## What aacps-ai-policy does with it

This return answers AP-03's filing of 2026-11-27, all four items. The changes are on seldon's branch
`worktree-majestic-meandering-newt`. They reach aacps when seldon's dispatcher merges it, because aacps runs seldon's
editable primary checkout.

### Your question: is `project new` meant to run in a dispatched worktree?

Yes. From a linked worktree it now writes what it writes from the primary. The one exception is the launchd job:
the `plist` and `enable` steps report `skipped` and give the command to run from the primary after the merge. aacps
already has its job loaded, so this does not affect aacps.

### Which of AP-03's hand-written lines the commands now produce

1. **`decisions.repository: aacps-ai-policy`.** `project new` now writes this value from a dispatched worktree (it
   uses the primary checkout's directory name). The hand comment above it, "AP-03: `seldon project new` wrote
   `repository: cozy-inventing-diffie` ... Filed to seldon by AP-03.", is now history. The standard comment is the
   four lines above it.
2. **The environment refusal.** Gone. Siblings are looked for beside the primary checkout, so a dispatched run exits
   0.
3. **`prior_art:` with `ref: ../seldon/seldon.yaml#prior_art` and `gate.baseline: docs/design/AD-036_baseline.txt`.**
   The new `prior_art` step writes exactly these three lines, with a standard comment. It writes the baseline from
   `git ls-files docs/design`, as AP-03 did by hand, so AP-03's three notes are what it would have listed. aacps
   already has both, so the step reports `ok` and changes neither. The sentence in aacps's comment, "No seldon command
   writes the block (`seldon project new` does not) ...; filed to seldon by AP-03", is no longer true.
4. **`docs.projections`.** AP-03 wrote nothing by hand here, and no command could. The new `projections` step
   declares the standard set: factory F-014's StRS, SyRS, ICD and RTM under `docs/se/`, with factory's columns. It
   writes the four files with seldon:projection markers, rendered from aacps's graph, and authors no requirement.
   That clears the spec check's `projections_declared` WARNING. Once the files exist, `projection_files_present`,
   `requirements_regenerate_clean` and `rtm_regenerates_clean` pass with 0 requirements.

### What aacps does, after seldon's merge

0. First check that seldon has merged SEL-057. Run this from aacps-ai-policy's primary checkout, or with the
   primary's path:

       grep -q 'def projections_step' ../seldon/seldon/core/project_new.py

   If it exits non-zero, the merge has not happened yet. Stop and report "waiting on seldon SEL-057's merge". Do not
   run step 1 yet: on the old code it would repeat AP-03's results. The check matches a function name, not a commit,
   because the dispatcher rebases before it merges and the commit hash changes.
1. In aacps-ai-policy, in a dispatched task's worktree or in the primary checkout, with Neo4j running. Paste this
   line:

       seldon project new .

   Expected result: `projections  changed  seldon.yaml + docs/se/strs.md + docs/se/syrs.md + docs/se/icd.md +
   docs/se/rtm.md`. Every other step is `ok`, nothing is refused, the exit is 0, and the command commits what it
   wrote. If it reports the graph cannot be read, start Neo4j and run the same line again.
2. Optional, your prose: drop or update the two now-false comment sentences named in items 1 and 3 above.
3. Not a command's job: aacps's requirements are the operator's needs. Each one is added with `seldon req add
   --document docs/se/strs.md ...` (or `syrs.md` / `icd.md`), then `seldon docs generate requirements` and `seldon
   docs generate rtm`.

The `corpus/inbox` worktree link AP-03 met is the 2026-11-25 factory filing, which SEL-052 answered. The fix is on
the consumer's side: stop tracking `corpus/inbox/.gitkeep` and ignore `/corpus/inbox` (no trailing slash), so the
link can be made.

## Part A: apply it

Acceptance:
- `check: test -f cc_tasks/2026-11-27_AP-04_seldon_project_new_is_right_in_a_dispatched_worktree_and_commands_writ_RESULT.md` (the RESULT says what was applied, and what was not)
