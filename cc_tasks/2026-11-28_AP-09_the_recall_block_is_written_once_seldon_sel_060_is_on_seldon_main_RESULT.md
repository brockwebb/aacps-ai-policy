# RESULT: AP-09, the recall block is written once seldon SEL-060 is on seldon main

**Date:** 2026-11-27 (local; task dated 2026-11-28Z). **Session:** Claude Code (headless), worktree
`worktree-refactored-herding-lampson`. **Addenda:** none (globbed `*AP-09*ADDENDUM*`: no match).
**Model calls:** none of its own. **Network:** none.

Recall used: none

This repository had no `recall:` block when the task was registered, so it was handed no hits. SEL-060's RESULT
was read in full, as the task says, and its "For aacps-ai-policy" section is what was applied.

## Part A

0. `grep -q 'def recall_step' /Users/brock/GitHub/seldon/seldon/core/project_new.py`: exit 0. SEL-060 is on seldon
   main (seldon main head `e52e14e`, after `c1b6be3 result(SEL-060)`).
1. `seldon project new .` from this worktree, EXIT=0. Only `recall` and `commit` say `changed`:
   - `recall  changed  seldon.yaml + recall.ref ../seldon/seldon.yaml#recall`
   - `commit  changed  5a85596: 1 path(s)`. `project new` made the commit itself, through the hooks:
     `seldon.yaml`, 12 lines added.
   - Every other step was `ok` or `skipped`: `adopt` (no `--dispatch`) and `graph` (no `--graph`). There is nothing
     else to report.
   - The block it wrote is `recall: {ref: ../seldon/seldon.yaml#recall, served: {enabled: false, k: 20, rrf_k: 60, graphs: {}}}`,
     with a comment that cites RECALL-001, AD-031-R5/R6 and SEL-060.
2. The command
   `python -c "import yaml; from seldon.core import recall as R; print(R.settings(yaml.safe_load(open('seldon.yaml')), '.').selection['mode'])"`
   printed:

   ```
   touch
   ```

   EXIT=0. The `ref:` is resolved relative to the primary checkout (`recall.py` line 113), so it reads
   `/Users/brock/GitHub/seldon/seldon.yaml` from this worktree too. A missing target raises `RecallError`; it does
   not fall back silently.
3. Committed on the task branch: `5a85596` (the block, by `project new`) and this RESULT.

## Applied and not applied

- **Applied:** the `recall:` reference block in `seldon.yaml`.
- **Not applied, and not asked for:**
  - `--dispatch` and `--graph`. The dispatch block already exists (AP-02).
  - Nothing was merged, pushed or completed. The dispatcher merges and completes.

## Acceptance

- `grep -q 'def recall_step' /Users/brock/GitHub/seldon/seldon/core/project_new.py`: passes.
- `grep -q '^recall:' seldon.yaml`: passes (line 215).
- This RESULT exists.
