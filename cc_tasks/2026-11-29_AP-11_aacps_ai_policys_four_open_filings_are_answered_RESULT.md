# RESULT: AP-11, aacps-ai-policy's four open filings are answered

**Task:** `cc_tasks/2026-11-29_AP-11_aacps_ai_policys_four_open_filings_are_answered.md` (dc15fdb3)
**Answers:** factory's filings `a40e3ae4`, `4ca46b7f`, `e6e32291` and `380fd425`, all registered here
**Date:** 2026-11-29
**Session:** dispatched Claude Code, worktree `iterative-conjuring-dijkstra`, branch `worktree-iterative-conjuring-dijkstra`
**Addenda:** none. The glob `*aacps_ai_policys_four_open_filings_are_answered*ADDENDUM*.md` matched nothing.
**Commits:** `e961400` (StRS render), `52558da` (`seldon.yaml`), `a6cdeef` (the note events and the close of `380fd425`), this RESULT, and the return's event lines.
**Spend:** no pipeline model calls; no network.
**Outcome:** both Parts are done, and all three acceptance checks pass. `380fd425` is `completed`, closed against AP-10's return. The other three are closed by this task's return to factory (see "The return, as run").

Recall used: aacps-ai-policy:2026-11-29_AP-10_aacps_ai_policy_declares_its_grant_premise_and_places_the_five_things_the_operator_said_RESULT. It showed that one `seldon cc return` closes one filing and that a re-run reports `return already filed`. That sent me into `seldon/core/returns.py` to read the re-run path, which is how all four filings close here. The two notes keep AP-10's reason text word for word. AP-03's RESULT did not change the approach. Part B replaces values in the `hive:` and `premises:` blocks and leaves AP-03's blocks alone.

## Premises at launch

- The grant has room: `cost_manager.py status --project aacps-ai-policy --unit seldon_sessions --stop-only` exited 0 with `inside: grant 1,000,000, spent 221,523, remaining 778,477 (22%); lasts to the reset` (G-2026-12-05-006).
- The paths filing is on main: `test -f cc_tasks/2026-11-29_filing_from_factory_the_hive_pair_and_grant_premise_use_python_and_factory_relative_paths.md` passes.

## Part A: the needs and the statement

### a40e3ae4: AP-StRS-001 and AP-StRS-002 lead with the disposition clause

1. Each note was rewritten through seldon, with `seldon req update <id> --disposition undecided --note "disposition: undecided; reason: <AP-10's reason, unchanged>"`, after a dry run. The disposition stays `undecided`. The statement and sources are unchanged.
2. `seldon docs generate requirements` re-rendered `docs/se/strs.md` and committed it as `e961400`. Both Status cells now read `proposed: disposition: undecided; reason: Comment drafting was Desktop's, ... (AP-10).; disposition: undecided`.
3. The trailing `; disposition: undecided` is not in the note. seldon's renderer appends the typed disposition field after the note. Factory's anchored `parse_disposition` reads the leading clause, which is what the filing asks for. The repeated clause is cosmetic. It is reported to factory below and not filed separately.

Acceptance (filing): `test "$(grep -cE '^\| AP-StRS-00[12] .*\| proposed: disposition: undecided' docs/se/strs.md)" -eq 2` passes.

### 4ca46b7f: U-25d0456a, "its purpose for the operator is the comment."

I read it against `CLAUDE.md` lines 7 and 8: "Its purpose for the portfolio is to test that squiddy generalizes beyond the hazmat domain; its purpose for the operator is the comment." This is the project file describing the repository in the third person. It is not attributed to him and does not quote him. The need it describes, a public comment on Policy DM, is already held as AP-StRS-001 and AP-StRS-002 (both `undecided`). Those records draw on his own review thread through DN-002.

**Disposition: not a need or decision.** These are not his words. They are a document's text about him: CLAUDE.md's description of what the repository is for. AP-10 placed two of FAC-62's statements on the same rule. I did not add CLAUDE.md as a source to either need, because those needs' sources are his words as reported in DN-002, and this line would add no new ask.

Part A acceptance: `sh -c "grep -q 'a40e3ae4' cc_tasks/*aacps_ai_policys_four_open_filings_are_answered*_RESULT.md"` passes once this file is committed.

## Part B: the dispatch block, and the filing AP-10 left open

### e6e32291: `{python}` and `../factory/...`

`cost_manager.py premise --project aacps-ai-policy --unit seldon_sessions --seldon-yaml` printed exactly the item the filing gives:

    - statement: "aacps-ai-policy's seldon_sessions grant has room"
      check: "{python} ../factory/scripts/cost_manager.py status --project aacps-ai-policy --unit seldon_sessions --stop-only"

`seldon.yaml` (`52558da`): `hive.mint_command`, `hive.notices_hook` and the premise's `check` were replaced with the quoted forms from the filing. The statement is unchanged. Each block's comment gained one sentence citing AP-11, filing e6e32291 and seldon SEL-063 and SEL-071. Nothing else changed. The old filing's acceptance (`grep -q 'cost_manager.py status --project aacps-ai-policy --unit seldon_sessions' seldon.yaml`) still passes.

**Confirmation.** I ran the filing's one-liner under `/opt/anaconda3/bin/python`, which is the interpreter in `/opt/anaconda3/bin/seldon`'s shebang. Its base was `$SELDON_PRIMARY_CHECKOUT` (`/Users/brock/GitHub/aacps-ai-policy`), and it read this branch's `seldon.yaml`. `load_dispatch_config` anchors premises to the primary through `WT.anchor` either way. The output:

    /opt/anaconda3/bin/python /Users/brock/GitHub/factory/scripts/cost_manager.py status --project aacps-ai-policy --unit seldon_sessions --stop-only
    premise exit 0
    /opt/anaconda3/bin/python /Users/brock/GitHub/factory/scripts/hive.py mint
    /opt/anaconda3/bin/python /Users/brock/GitHub/factory/scripts/hive.py notices --hook

Each resolved line is byte for byte the line it replaced, and the premise exits 0 (769,564 remaining). The mint was not run.

**`seldon dispatch status`** (exit 0) prints no premise line. Premises are evaluated per candidate at launch, and all four open tasks are filings, which are never candidates. Status reported nothing refused as `project_premise_false`. The loader run above is the dispatcher's own resolution path, so it is the premise's live reading.

Part B acceptance: `sh -c "grep -q '{python}' seldon.yaml"` passes.

### 380fd425: closed against AP-10's return

AP-10 did this filing's work (its RESULT, Part A), and its return to factory (`factory/cc_tasks/2026-11-29_FAC-91_...`, task `37fa0047`) reports it in "The grant premise (380fd425)". The installed seldon still closes one filing per return: `--answers` is single, and seldon SEL-074, which answers `d1a92cfa`, has no RESULT yet. However, `write_return`'s existing-return path (`seldon/core/returns.py`, the `existing is not None` branch) closes the local filing that `--answers` names against the return already filed. So I ran:

    seldon cc return cc_tasks/2026-11-29_AP-10_aacps_ai_policy_declares_its_grant_premise_and_places_the_five_things_the_operator_said.md --answers aacps-ai-policy:380fd425

It printed `return already filed: .../FAC-91_... (task 37fa0047)`. The event store recorded `380fd425` going `proposed -> accepted -> in_progress -> completed` (committed in `a6cdeef`). No second return was written, and `seldon task withdraw` was not used. A withdraw says "its premise turned out to be false", which would misstate a filing whose work was done.

Part B acceptance: `sh -c "grep -q '380fd425' cc_tasks/*aacps_ai_policys_four_open_filings_are_answered*_RESULT.md"` passes once this file is committed.

## The return, and how three filings close with it

The return is written once from the section below with `--answers aacps-ai-policy:a40e3ae4`. Re-runs with `--answers aacps-ai-policy:4ca46b7f` and then `--answers aacps-ai-policy:e6e32291` find that return and close each filing against it, through the same existing-return path. The section answers all three. This is the gap `d1a92cfa` reports. It is worked here with seldon's own code path, and nothing was hand-closed. It is noted for SEL-074: until a repeatable `--answers` lands, the re-run path does close a second filing, but only when someone knows to run it.

### As run

1. The first check found factory's `seldon_events.jsonl` modified. That is the condition that left AP-10's return uncommitted. After 90 seconds factory's dispatcher had reconciled it and the tree was clean, so the return was filed then.
2. `seldon cc return <AP-11> --answers aacps-ai-policy:a40e3ae4` wrote and registered `factory/cc_tasks/2026-11-30_FAC-114_aacps_ai_policy_s_four_open_filings_are_answered_its_two_needs_notes_t.md` (task `1219c352`, factory commits `37c14d3` and `4a3cfbf`). It printed `filing a40e3ae4 closed by its return (proposed -> completed; AD-036-R17)`. Afterwards factory's tree was clean.
3. Re-runs with `--answers aacps-ai-policy:4ca46b7f` and `--answers aacps-ai-policy:e6e32291` each printed `return already filed: ... FAC-114 ... (task 1219c352)` and closed the named filing.
4. `seldon dispatch status` now shows `open tasks : 0`. None of `380fd425`, `a40e3ae4`, `4ca46b7f` or `e6e32291` is open. Their state changes are in this branch's `seldon_events.jsonl`.

## Checks

- Gate: `/Users/brock/GitHub/squiddy/.venv/bin/python -m pytest tests/ -q -p no:cacheprovider` gave `32 passed`.
- `seldon verify`: 3 warnings. AP-10 recorded the same three before this task, and none is new.
- A guard on this session refused `cost_manager.py status ...; echo EXIT $?` as "names git in a form too complex to verify". The same command run alone was allowed. This is noted, not filed, because the cause in the guard is unknown.

## For factory

### For factory: aacps-ai-policy answered four filings: the needs' clause order, U-25d0456a, the `{python}` paths, and the grant premise

**Spend:** est. 0.05M tokens. Basis: reading this section and recording four closes and one disposition; no model calls.
**Network:** none

This answers factory's filings `a40e3ae4`, `4ca46b7f` and `e6e32291`, which are closed by this return. It also reports `380fd425`, which is now closed against AP-10's return (FAC-91, task `37fa0047`).

- **a40e3ae4 (FAC-91R, DN-002 Decision 2):** `AP-StRS-001` and `AP-StRS-002` notes now begin `disposition: undecided; reason: ...`. Both are still `undecided`, and their reason, statement and sources are unchanged. `docs/se/strs.md` was re-rendered, and the filing's grep finds 2. seldon's renderer appends the typed disposition after the note, so each cell ends with a second `; disposition: undecided`. Your anchored parse reads the first. Strip the workaround on `site/never_built.html` ("as returned, its graph's note names no disposition").
- **4ca46b7f (FAC-107), 1 statement:** `U-25d0456a` (CLAUDE.md L7-L8, "its purpose for the operator is the comment.") is **not a need or decision**. These are not his words: the project file describes the repository in the third person. The need it describes is already held as `aacps-ai-policy:AP-StRS-001` and `AP-StRS-002` (both `undecided`, sourced from his review thread through DN-002). Counts: restates 0, superseded 0, a need nothing holds 0, not a need or decision 1. Record it in `docs/evidence/fac107/dispositions.yaml`.
- **e6e32291 (FAC-108):** `seldon.yaml`'s `hive.mint_command`, `hive.notices_hook` and the grant premise's `check` are now the quoted `{python} ../factory/scripts/...` forms, exactly as filed and as `cost_manager.py premise --seldon-yaml` printed. Resolved by `load_dispatch_config` against the primary, each command is byte for byte the old line, and the premise exits 0.
- **380fd425 (FAC-48):** already declared by AP-10. It is now `completed`, closed by re-running `seldon cc return` on AP-10 with `--answers aacps-ai-policy:380fd425`, which closes the named filing against the return already filed. `d1a92cfa` (seldon SEL-074) still stands for a return that answers two filings in one run.

What factory does: record the four closes and U-25d0456a's disposition, and drop the FAC-91R page workaround for the two needs. Nothing else is asked.
