# RESULT: AP-13, aacps-ai-policy's tracked .gitignore gains seldon SEL-212's .DS_Store rule through seldon project new

**Task:** `cc_tasks/2026-12-10_AP-13_aacps_ai_policys_tracked_ignore_file_gains_sel212s_ds_store_rule_through_seldon_project_new.md` (58bf8c46)
**Date:** 2026-12-09 (local; the task is dated 2026-12-10)
**Session:** dispatched Claude Code, worktree `hashed-beaming-rose`, branch `worktree-hashed-beaming-rose`
**Addenda:** none. The glob `*AP-13_aacps_ai_policys_tracked_ignore_file_gains_sel212s_ds_store_rule_through_seldon_project_new_ADDENDUM*.md` matched nothing.
**Commits:** `fc6f51b` (the `.gitignore` rule, made by `seldon project new`), then the evidence and this RESULT.
**Spend:** no pipeline model calls; no network.
**Outcome:** Part A is done. Both acceptance checks pass. `seldon project new` wrote and committed the rule, which changed `.gitignore` only. It did so on the second run, on seldon's current release. The first run, on this session's pinned release, did not have SEL-212's step (see the finding below).

Recall used: none. AP-11's RESULT set the format of this file and did not change the approach.

kind:stuck:dirty_tree:other | seen before: 11 (seldon:MODEL-002, seldon:SEC-001, squiddy:SUITE-001, factory:FAC-04, factory:FAC-09, factory:FAC-73, factory:FAC-75, factory:FAC-161, seldon:SEL-164, critical-thinking-ai:CTAI-087) | cause: aacps-ai-policy has no rule for `.DS_Store` at any layer (tracked `.gitignore`, `.git/info/exclude` or global), so the first one Finder writes leaves the tree dirty (record: seldon cc_tasks/2026-12-10_SEL-212_seldon_project_new_writes_a_tracked_ignore_rule_for_ds_store_as_it_doe_RESULT.md "For factory") | change: removes the cause | sfv: none (an untracked file with no tracked ignore rule, a deterministic cause)

## Part A, as run

The full reports are in `docs/evidence/ds_store_tracked_rule/applied.md`.

1. `grep -n DS_Store .gitignore` printed nothing (exit 1), as expected.
2. The bare `seldon project new .` reported `ignore ok .seldon/ ignored` and committed nothing. A second run with
   `SELDON_RELEASE=cad05a33ec31ad38cb406b8ba66ddd8e11c52628` (the release `~/.seldon/releases/current` links to)
   reported `ignore changed .gitignore + .DS_Store` and `commit changed fc6f51b: 1 path(s)`. Neither run was given
   `--dispatch`, `--force-init` or `--graph`. Both ran against this worktree only.
3. `git show --stat fc6f51b` shows `.gitignore | 3 +++` and nothing else. It added the blank separator line,
   `# macOS Finder's per-folder file; never a record (SEL-212).` and `.DS_Store`. No revert or hand edit was needed.
4. `git check-ignore -v --no-index .DS_Store` and the same for `docs/.DS_Store` both give `.gitignore:38:.DS_Store`.
   That is the tracked file, not `.git/info/exclude`. No `info/exclude` line was added.

Acceptance:
- `grep -qx ".DS_Store" .gitignore` passes.
- `test -f docs/evidence/ds_store_tracked_rule/applied.md` passes.

## Other writes

- The first run's `refspec` step added `+refs/seldon/*:refs/remotes/origin/seldon/*` to `remote.origin.fetch` in the
  repository's shared `.git/config` (SEL-096). That is git config, not a tracked file. It is the step's intended
  effect, and the second run found it present.
- To diagnose the first run, I called `ignore_step` once directly from the live seldon checkout. It appended the same
  lines. I discarded that with `git checkout -- .gitignore` and confirmed a clean tree before the second run.

## For the next check-in: a finding for seldon (the task's premise, not this repository)

**Observed:** in a dispatched session, `seldon project new .` did not run SEL-212's step, although SEL-212 is merged.
**Cause:** the session's environment carries `SELDON_RELEASE=f0db82cb28d0778d2b00cd566282606d5650c780`.
`seldon/release.py` `repin()` exec's the console script on that release. It was built at 2026-12-09T23:42:53Z, before
SEL-212 (its `project_new.py` has no `OS_FILE_LINE`). `current` had moved to `cad05a33` at 2026-12-10T02:31:48Z.
The task's Why reasoned from `seldon.core.project_new.TRACKED_IGNORE_LINES` existing in the primary checkout. That holds
for a bare `import seldon` but not for the `seldon` command inside a dispatched pass, which runs its launch release
(AD-037-R14).
**Effect:** a task that applies a newly merged seldon step through the seldon CLI can be dispatched on a pass pinned
before that merge. The step then reports `ok` and does nothing, with exit 0, so it fails silently. The task's own
step 3 instructions would have found nothing to commit, and only the acceptance grep would have caught it.
**For factory to choose between:**
- (a) Task authors who depend on a fresh seldon step state the minimum release, and the session checks
  `RELEASE.json` against it.
- (b) The dispatcher refuses or re-pins a pass whose task names a seldon commit newer than its release.

This session worked around it by naming `current` in `SELDON_RELEASE` for the one command.
