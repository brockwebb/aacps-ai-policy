# AP-04 RESULT: waiting on seldon SEL-057's merge; the inbox link fix is applied

**Date:** 2026-11-27
**Status:** Part A partly applied. Steps 1 and 2 are NOT applied: the gate in step 0 failed.
**Addenda:** none existed.

## Step 0: has seldon merged SEL-057? No.

- `grep -n 'def projections_step' ../seldon/seldon/core/project_new.py` (seldon's primary checkout, which aacps runs)
  found nothing. The primary has `ignore_step`, `marker_step` and `graph_step`, but no `prior_art_step` or
  `projections_step`. SEL-057's `_RESULT.md` is also absent from the primary's `cc_tasks/`.
- The change does exist on seldon's unmerged branch. The worktree `seldon/.claude/worktrees/majestic-meandering-newt`
  has `prior_art_step` (line 367) and `projections_step` (line 461), plus SEL-057's RESULT.

The task's instruction is explicit: on the old code, step 1 would repeat AP-03's results. So:
**waiting on seldon SEL-057's merge.**

## Not applied, and why

| Step | State | Why |
|---|---|---|
| 1. `seldon project new .` | not run | Gated on step 0. On the current code it would again write `repository:` from the worktree name and refuse the environment step. |
| 2. Drop the two now-false comment sentences in `seldon.yaml` (the `decisions.repository` note and the `prior_art` note) | not done | They are still true until the merge lands. Editing them now would make the file describe code aacps does not run yet. |
| 3. Requirements via `seldon req add` | not done | This is the operator's work, not a command's (the task says so). |

## Applied: the `corpus/inbox` worktree link (SEL-052's consumer remedy)

The task notes that AP-03's missing link was the 2026-11-25 factory filing, which SEL-052 answered with a fix on the consumer's
side. That fix does not depend on SEL-057, so it is applied here, as SEL-052's RESULT ("For factory", item 1) gives it:

- `git rm --cached corpus/inbox/.gitkeep`.
- In `.gitignore`, `corpus/inbox/*` and `!corpus/inbox/.gitkeep` are replaced by `/corpus/inbox`, with a comment. There
  is no trailing slash because the link is a symlink, which a `dir/` pattern does not match.
- Verified: `git check-ignore -v` matches `corpus/inbox`, `corpus/inbox/.gitkeep` and `corpus/inbox/x.pdf`, all on
  `.gitignore:6:/corpus/inbox`. `git status` shows only the two intended changes.
- At the merge, git removes the empty `.gitkeep` from the primary's working tree. The primary's `corpus/inbox/`
  directory and its hand-acquired PDFs stay where they are, because they are ignored and untracked. Worktrees
  dispatched after the merge no longer get a tracked `corpus/inbox/` directory, so `dispatch.worktree_links` can make
  the link. That clears AP-03's 18 `held-absent` findings from `squiddy manifest validate` when it runs on a worktree.
  This needs confirming on the next dispatched run; it could not be confirmed from this worktree, because this
  worktree was created while the directory was still tracked.

Test suite: `pytest tests/ -q` gave 31 passed and 1 skipped.

## What happens next

When seldon's dispatcher merges SEL-057, re-run this task's steps 0 to 2, in the primary checkout or a dispatched
worktree, with Neo4j running:

    grep -q 'def projections_step' ../seldon/seldon/core/project_new.py && seldon project new .

Expected: `projections  changed  seldon.yaml + docs/se/{strs,syrs,icd,rtm}.md`, every other step `ok`, exit 0. Then edit
the two `seldon.yaml` comment sentences named in the task's items 1 and 3.
