# AP-05 RESULT: `seldon project new` wrote the SE projections; the two stale comments are gone

**Date:** 2026-11-27
**Status:** Part A done. All five steps ran; nothing was refused and nothing was filed.
**Addenda:** none existed (no `*AP-05*ADDENDUM*` file).
**Premise:** `cost_manager.py status --project aacps-ai-policy --unit seldon_sessions --stop-only` returned exit 0
("no grant: not enforced; 349,767 spent this week").
**Read first:** AP-04's task file and RESULT; seldon's SEL-057 RESULT ("For aacps-ai-policy" and "What aacps does,
after seldon's merge").

## Step 1: the gate passes

`grep -n 'def projections_step\|def prior_art_step' "$SELDON_PRIMARY_CHECKOUT/../seldon/seldon/core/project_new.py"`
found `prior_art_step` at line 367 and `projections_step` at line 461, with exit 0. SEL-057's `_RESULT.md` is in
seldon's primary `cc_tasks/`.

## Step 2: `seldon project new .` in this worktree

The output, verbatim:

    git          ok       already a git repository
    init         ok       seldon.yaml present
    ignore       ok       .seldon/ ignored
    prior_art    ok       prior_art block and its baseline present
    hooks        ok       installed
    adopt        skipped  no --dispatch
    environment  ok       environment, secret scan and stations present
    decisions    ok       decision register declared
    marker       ok       `verifies` marker registered in pytest.ini
    projections  changed  seldon.yaml + docs/se/strs.md + docs/se/syrs.md + docs/se/icd.md + docs/se/rtm.md
    graph        skipped  no --graph
    commit       changed  27f8910: 5 path(s)
    EXIT=0

This matches SEL-057's expected result. The one difference from the task's wording: the step it skips is `adopt`
("no --dispatch"), not `plist`/`enable`. Without `--dispatch`, the launchd steps are never reached. aacps's job is
already loaded, so this has no effect.

- The `decisions` step reported `ok` on `repository: aacps-ai-policy`, and the `environment` step was not refused.
  Both AP-03 defects are gone when the command runs from a dispatched worktree.
- `prior_art` reported `ok`. AP-03's hand-written block and its baseline are what the command would have written.
- Commit `27f8910` adds a `docs.projections` block to `seldon.yaml`, with StRS, SyRS, ICD and RTM declared using
  factory F-014's columns. It also adds the four files under `docs/se/`, each with `seldon:projection` markers and 0
  requirements.
- A second run after step 3 printed `nothing changed; already a project`, with `projections ok` and exit 0. That
  confirms the run is idempotent and that the comment edits do not count as drift.

## Step 3: the two comment sentences

I made both edits in the commit after `27f8910`. Parsing `seldon.yaml` before and after the edit with
`yaml.safe_load` gives the same result, so no key changed.

- **Over `decisions:`.** I removed the three-line AP-03 note ("`seldon project new` wrote `repository:
  cozy-inventing-diffie` ... Filed to seldon by AP-03."). SEL-057 fixed this, and the four standard AD-033 lines above
  it remain.
- **Over `prior_art:`.** "No seldon command writes the block (`seldon project new` does not), so it is the ADDENDUM's
  lines verbatim; filed to seldon by AP-03." became: "AP-03 wrote the ADDENDUM's lines by hand; since seldon SEL-057,
  `seldon project new`'s `prior_art` step writes these same lines and the baseline, and reported `ok` on this block in
  AP-05." I kept the history of who wrote the block. Only the sentence that was no longer true was replaced.

## Step 4: the worktree link and the manifest

- `test -L corpus/inbox` exits 0: `corpus/inbox -> /Users/brock/GitHub/aacps-ai-policy/corpus/inbox`. The dispatcher
  made the link, which confirms the AP-04 fix on its first dispatched run, as AP-04 asked.
- `../../../../squiddy/.venv/bin/squiddy manifest validate --graph graphs/aacps-policy-dm` from this worktree returned
  `aacps_policy_dm: CLEAN; 48 entries; 0 finding(s) (none); held files checked 33, hashed 33, evicted 0, dropped 0;
  archive root none; spec 1.1.0`, with exit 0. AP-03's 18 `held-absent` findings on a worktree are cleared. The note
  "no archive root declared" is the same informational note AP-03 recorded on the primary, not a finding.

## Step 5: tests

`python -m pytest tests/ -q -p no:cacheprovider`: **32 passed**. Running it under the gate's interpreter
(`../squiddy/.venv/bin/python`) also gave 32 passed. AP-04 reported 31 passed and 1 skipped. The previously skipped
test now runs, which is consistent with the inbox link now being present.

## Acceptance

- `test -f docs/se/strs.md`: present (commit `27f8910`).
- `test -f docs/se/rtm.md`: present (commit `27f8910`).
- `grep -q 'projections:' seldon.yaml`: present.
- This RESULT file: present.

## Not done, by design

- Requirements (`seldon req add --document docs/se/{strs,syrs,icd}.md ...`) are the operator's needs, not a
  command's. The projections render with 0 requirements. The counts line reads `0 requirements: ; 0 with no
  verifying test`, which is the renderer's existing empty-status output, recorded as harmless in SEL-057's "Not done".
- No merge, push or `seldon cc complete`. The dispatcher does those.
