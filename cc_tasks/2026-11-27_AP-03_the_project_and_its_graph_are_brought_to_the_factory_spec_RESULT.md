# RESULT: AP-03, the project and its graph are brought to the factory spec

**Task:** `cc_tasks/2026-11-27_AP-03_the_project_and_its_graph_are_brought_to_the_factory_spec.md` (1cc5fcf6)
**Date:** 2026-11-27
**Session:** dispatched Claude Code, worktree `cozy-inventing-diffie`, branch `worktree-cozy-inventing-diffie`
**Addenda:** none existed.
**Commits:** `c6d1ae9`, `5224a36`, `191e3b9`, `9f06e7d`, `7e1544f`, and this RESULT.
**Acceptance:** `sh -c "grep -q '^prior_art:' seldon.yaml"` passes.
**Spend:** zero pipeline model calls; no network.

## Outcome

Of the five findings in the 2026-11-26 filing, three were fixed: the prior-art block, the decision register and the graph's `.gitignore`.

The SE-documents WARNING stands. No command writes `docs.projections`, so it was filed to seldon rather than hand-built.

Two things are new since the filing:

- **The squiddy graph cell went CRITICAL again for a new reason.** squiddy `42e15fa1` (SQ-151) landed at 05:43, during this session. It added a base `StatedIn` that collides with this graph's own `StatedIn`, and its base-schema comment changes every graph's rendered schema. This project's side is fixed (`override: true`). The render waits on the kit, and that is filed.
- **`seldon verify` gained two WARNINGs.** Both appear only now that the prior-art block exists or the gate is checked; neither has a command to fix it. Details are under step 1.

## Part A

### Step 1: each finding, by the tool's own command

| Finding (2026-11-26) | What was run | Outcome |
|---|---|---|
| `prior_art_block` CRITICAL | No command writes it: `seldon project new` has no prior-art step, and SEL-052 RESULT already lists this under "Not done". AD-036 ADDENDUM 03 §2.1 gives the exact lines every other repository uses. | The ADDENDUM's reference block was added verbatim (`191e3b9`), with this repository's own `docs/design/AD-036_baseline.txt` listing the three design notes on main at `b831ef6`. `seldon verify` reports Prior art ✓. Filed to seldon (item 3). |
| `seldon_verify` WARNING (no decision register) and `seldon_yaml_project_new_blocks` WARNING (no `decisions.repository`) | `seldon project new . --graph aacps-policy-dm` (`5224a36`) | It wrote the `decisions:` block, `.seldon/` in `.gitignore` (SEL-020) and `pytest.ini` with the `verifies` marker (AD-013-R5). It also wrote `repository: cozy-inventing-diffie`, the worktree's directory name. That was corrected to `aacps-ai-policy` with a comment (`191e3b9`). It also refused the environment step falsely, because it looks for siblings beside the worktree. `seldon decision check`: `register: clean`. Both defects filed to seldon (items 1 and 2). |
| `projections_declared` WARNING | No command declares projections. `seldon docs generate` renders only declared ones, and `seldon req list` shows 0 requirements. | Not hand-built, per Part A step 1. Filed to seldon (item 4). |
| `artifacts_match_spec` CRITICAL (missing `.gitignore`; `config.yaml` drifted, found at this session's start) | `squiddy init graphs/aacps-policy-dm --render` (`c6d1ae9`) | It wrote `.gitignore` (DN-056 R-250) and re-rendered `config.yaml`. The kit now renders `visibility: private` on the inbox source; that is the graph's publish valve, not the GitHub repository's visibility, which F-041 governs. The same check then surfaced `emitter-cannot-write` (SQ-146), fixed as described below. At 05:42 `--check` matched graph.yaml. |
| (new) `emitter-cannot-write`: the emitter builds Person, AuthoredBy, Organization and AffiliatedWith for kind `work` | Neither remedy the kit offers fits. All 48 entries are kind `work`. No entry names an author, so declaring the classes would be a schema epoch for classes nothing would produce. | `emit.py` (seeded, so the graph's own file) now guards the authorship half with the K-001 guard the seed already uses for `Decision` (`c6d1ae9`). New test `tests/test_emit_authorship_guard.py` (`9f06e7d`): on the pre-AP-03 emitter, 2 of its 3 tests fail with `KeyError: 'Person'`; on the guarded emitter all 3 pass. Filed to squiddy (83c15615): the seed is unguarded and the refusal names no guard. |
| (new, during the session) `FATAL: class 'StatedIn' is already defined in base.yaml` | squiddy SQ-151 (`42e15fa1`, 05:43) | `override: true` added to this graph's `StatedIn` (`7e1544f`). That is the kit's named remedy, and the two classes really are different. `--render` then refused, calling it a schema epoch. The whole schema difference is SQ-151's section comment rendered into the enums block, so no epoch was taken. Filed to squiddy (f5ad3cc4). |

`seldon verify` after these changes:

- Decision register ✓ and Prior art ✓.
- Two WARNINGs remain. Neither has a command to fix it, and neither was hand-built:
  - **Prior-art own graphs (AD-036-R27).** This appeared once the prior-art block existed. The graph has no retrieval index by AP-02's recorded choice ("no served search surface"). Building one would change the corpus, which this task rules out.
  - **Gate.** `dispatch.gate.slices` is not declared, so every task runs the whole suite (AD-034-R36). The suite takes about 1 s, so slicing buys nothing yet.

### Step 2: manifest validate and conformance

- **`squiddy manifest validate --graph graphs/aacps-policy-dm`, on the worktree:** 18 `held-absent`. `corpus/inbox` is declared in `dispatch.worktree_links`, but the link was not made, because the directory holds a tracked `.gitkeep`. seldon already has this filed: `2026-11-25_filing_from_factory_a_declared_worktree_link_to_a_tracked_directory_is_skipped_without_a_word.md`.
- **The same command on the primary checkout's graph (read-only):** `CLEAN; 48 entries; 0 finding(s); held files checked 33, hashed 33`. The notice "no archive root declared" is a note, not a finding. Giving the graph one (`--archive-inbox`) would move the corpus, which this task rules out.
- **`python -m squiddy.conformance run --graph graphs/aacps-policy-dm`** crashed: `ModuleNotFoundError: No module named 'tools'` in code-scope gate 20. That is the kit's problem, filed to squiddy (83c15615, item 2).
- **The same run with `--scope graph`:** exit 0, 11 PASS, 5 N/A (29, 30, 32, 33, 40, each with its reason), 0 FAIL.

**This project's:** the emitter guard and the `StatedIn` override, both done.
**The kit's:** the unguarded seed emitter, the refusal text, the unscoped conformance crash, and SQ-151's collision and comment. All filed.

### Step 3: the spec check, before and after

`/opt/anaconda3/bin/python /Users/brock/GitHub/factory/scripts/spec_check.py --repo aacps-ai-policy`

**Before** (10:38:26Z, primary checkout = main `b831ef6`; exit 2):

| repository | seldon project | prior-art block | dispatcher | decision register | SE documents | squiddy graph | secret scan | MCP server | operator's needs | cited works | handoff skill and hook | GitHub visibility |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| aacps-ai-policy | WARN / WARN | CRIT / — | OK / OK | n/a | WARN / — | CRIT / OK | OK / OK | n/a | n/a | n/a | n/a | — / WARN |

**After** (10:47:42Z, this branch at `7e1544f`; exit 3). The spec check reads `<base>/../aacps-ai-policy`, so it was pointed at the worktree with `--base /tmp/ap03_base/factory_base`, where `/tmp/ap03_base/{aacps-ai-policy,seldon,squiddy,factory}` are symlinks to the worktree and its siblings:

| repository | seldon project | prior-art block | dispatcher | decision register | SE documents | squiddy graph | secret scan | MCP server | operator's needs | cited works | handoff skill and hook | GitHub visibility |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| aacps-ai-policy | OK / WARN | OK / — | OK / OK | OK / OK | WARN / — | CRIT / OK | CRIT / UNKNOWN | n/a | n/a | n/a | n/a | — / WARN |

Reading the after row:

- **seldon project: WARN → OK installed.** The operating WARN is now the two `seldon verify` warnings from step 1, no longer the missing register.
- **prior-art block: CRIT → OK. Decision register: n/a → OK / OK.**
- **SE documents: WARN, unchanged.** Filed to seldon.
- **squiddy graph: CRIT, for a different reason.** At the start of the session it was the missing `.gitignore` and a drifted `config.yaml`. Both were fixed, and `--check` matched at 05:42. Now the CRIT is SQ-151's base-schema change, which landed during the session: `stale-spec` (WARNING, the override not yet rendered) and `drifted schema` plus `kit-changed base.yaml` (CRITICAL). The graph can render again once squiddy answers f5ad3cc4.
- **secret scan: CRIT / UNKNOWN is the worktree's artifact, not this repository's state.** The check runs `../squiddy/.venv/bin/python` relative to the real worktree path, `.claude/worktrees/`, which has no `squiddy` sibling. It was OK / OK on the primary checkout before. The same scan with the absolute path, from the worktree, gave `scanned 2 file(s); exit 0`.
- **GitHub visibility: WARN, unchanged by design (F-041).** The repository is public and stays public.

Factory's next spec check, run on the primary checkout after the merge, is the authoritative after reading.

### Step 4: the return

The return to factory is filed with `seldon cc return`; its outcome is recorded in the closing section below.

## Filed to the kits (F-002)

| To | Task | What |
|---|---|---|
| squiddy | 83c15615 `2026-11-27_filing_from_aacps_ai_policy_the_seed_emitter_builds_the_authorship_cla.md` | The seed emitter builds the authorship classes unguarded, and SQ-146's refusal names no guard. `conformance run` without `--scope` crashes in a consumer. |
| squiddy | f5ad3cc4 `2026-11-27_filing_from_aacps_ai_policy_sq_151_changed_an_existing_consumer_graph.md` | SQ-151's base `StatedIn` collides with this graph's, and its section comment changes every rendered schema, which R-290 says does not happen. |
| seldon | b0966092 `2026-11-27_filing_from_aacps_ai_policy_seldon_project_new_in_a_dispatched_worktre.md` | In a dispatched worktree, `project new` names the register after the worktree and refuses the siblings. No command writes `prior_art:` or `docs.projections`. |

**seldon registration warning:** b0966092's registration warned `event lines were NOT committed (store_dirty_before_registration)`. seldon's event store was already dirty before the registration ran. AP-03 did not touch seldon's tree (repository CLAUDE.md). seldon's standing dispatcher reconciles its own store.

## What is left, and for whom

- **squiddy (f5ad3cc4):** once SQ-151's comment no longer renders, run `squiddy init graphs/aacps-policy-dm --render` here, then `--check`. A follow-up task in this repository will need to do that.
- **seldon (b0966092):** a command for `docs.projections`. This project's requirements are the operator's needs and will be authored when there is a reason to have them.
- **The operator:** nothing. No step in this task needed his judgment.

## For factory

AP-03 answers factory's spec-check filing of 2026-11-26 (33768723). Merged at the dispatcher's next pass, this repository now has:

- the prior-art block, by reference to seldon's definition, with its own baseline;
- the decision register (`decisions.repository: aacps-ai-policy`), so `seldon decision check` is clean;
- the graph's `.gitignore` and a re-rendered `config.yaml`;
- an emitter that writes only the classes the spec declares.

Three cells will still show not-OK, none of them this project's to clear:

- **SE documents** stays WARNING. No seldon command declares projections; filed as seldon b0966092.
- **squiddy graph** is CRITICAL for a new cause, squiddy SQ-151 (`42e15fa1`), which landed during this task. It changed the rendered schema of an existing graph. Filed as squiddy f5ad3cc4. This project's half, the `override: true`, is done.
- **GitHub visibility** stays WARNING by F-041.

`seldon verify`'s two remaining warnings (own-graph reach, gate slices) have no command and no project-side fix this task allows. Running the spec check against a worktree misreads the secret-scan cell (relative `../squiddy`). Read the next primary-checkout run, not a worktree one.
