# AP-13 evidence: the tracked `.DS_Store` rule, applied through `seldon project new`

Task: `cc_tasks/2026-12-10_AP-13_aacps_ai_policys_tracked_ignore_file_gains_sel212s_ds_store_rule_through_seldon_project_new.md` (58bf8c46).
Run in the dispatched worktree `.claude/worktrees/hashed-beaming-rose` on 2026-12-09 (local), base `c6678bb`.

## Step 1: before

```
$ grep -n DS_Store .gitignore
(no output, exit 1)
```

No tracked rule existed. The task expected this.

## Step 2, first run: the session's pinned release, which predates SEL-212

```
$ seldon project new .
project new: /Users/brock/GitHub/aacps-ai-policy/.claude/worktrees/hashed-beaming-rose
  git          ok       already a git repository
  init         ok       seldon.yaml present
  ignore       ok       .seldon/ ignored
  refspec      changed  remote.origin.fetch += +refs/seldon/*:refs/remotes/origin/seldon/*
  prior_art    ok       prior_art block and its baseline present
  hooks        ok       installed
  adopt        skipped  no --dispatch
  environment  ok       environment, secret scan and stations present
  decisions    ok       decision register declared
  recall       ok       recall block present
  marker       ok       `verifies` marker registered in pytest.ini
  projections  ok       docs.projections declared and their files present
  graph        skipped  no --graph
  commit       ok       nothing to commit
EXIT=0
```

The ignore step covered only `.seldon/`. Here is why:

- This session's environment sets `SELDON_RELEASE=f0db82cb28d0778d2b00cd566282606d5650c780`. `seldon/release.py` `repin()`
  `execve`s the `seldon` console script onto that release, not onto the live checkout.
- Release `f0db82cb` was built 2026-12-09T23:42:53Z. Its `seldon/core/project_new.py` has no `OS_FILE_LINE`
  (`grep -c` gives 0).
- `~/.seldon/releases/current` links to `cad05a33ec31ad38cb406b8ba66ddd8e11c52628` (built 2026-12-10T02:31:48Z). That
  release has SEL-212's `OS_FILE_LINE` and `TRACKED_IGNORE_LINES` (`grep -c OS_FILE_LINE` gives 2).

The task's Why says "The installed `seldon` imports from seldon's primary checkout ... so the step is live." That is
true of a bare `python -c "import seldon"`. It is not true of a dispatched session's `seldon` command, which runs the
release the pass launched with.

This first run wrote no tracked file. Its only write was the `refspec` step, which added
`+refs/seldon/*:refs/remotes/origin/seldon/*` to `remote.origin.fetch` in the repository's shared `.git/config`
(SEL-096). That is not a tracked file.

To diagnose this, I also called `seldon.core.project_new.ignore_step` once directly from the live checkout. It
appended the rule. I discarded that with `git checkout -- .gitignore` and confirmed the tree was clean before the second
run, so the committed change below is the command's.

## Step 2, second run: the current release (has SEL-212)

```
$ SELDON_RELEASE=cad05a33ec31ad38cb406b8ba66ddd8e11c52628 seldon project new .
project new: /Users/brock/GitHub/aacps-ai-policy/.claude/worktrees/hashed-beaming-rose
  git          ok       already a git repository
  init         ok       seldon.yaml present
  ignore       changed  .gitignore + .DS_Store
  refspec      ok       remote.origin.fetch carries +refs/seldon/*:refs/remotes/origin/seldon/*
  prior_art    ok       prior_art block and its baseline present
  hooks        ok       installed
  adopt        skipped  no --dispatch
  environment  ok       environment, secret scan and stations present
  decisions    ok       decision register declared
  recall       ok       recall block present
  marker       ok       `verifies` marker registered in pytest.ini
  projections  ok       docs.projections declared and their files present
  graph        skipped  no --graph
  commit       changed  fc6f51b: 1 path(s)
EXIT=0
```

## Step 3: the commit

```
$ git show --stat HEAD
commit fc6f51b92b7aa037784168d9fc488be68b2031b2
    project: `seldon project new` (SEL-019)
 .gitignore | 3 +++
 1 file changed, 3 insertions(+)
```

```diff
 # Seldon's per-machine session state (lease, stuck streak, runtime logs); never a record (SEL-020).
 .seldon/
+
+# macOS Finder's per-folder file; never a record (SEL-212).
+.DS_Store
```

The commit changed only `.gitignore`, so no revert or hand edit was needed.

## Step 4: which rule ignores the file

```
$ git check-ignore -v --no-index .DS_Store
.gitignore:38:.DS_Store	.DS_Store
$ git check-ignore -v --no-index docs/.DS_Store
.gitignore:38:.DS_Store	docs/.DS_Store
```

Both name the tracked `.gitignore`, line 38. Neither names `.git/info/exclude`. No `info/exclude` line was added.

Acceptance: `grep -qx ".DS_Store" .gitignore` passes.
