# AP-11: aacps-ai-policy's four open filings are answered: its two needs' notes, the one statement nothing cites, its `seldon.yaml` paths, and the grant-premise filing AP-10 answered but could not close

**Status:** proposed
**Author:** the factory coordinator (factory FAC-110; F-044, DN-003), 2026-11-29. The project's four open filings, all of them factory's.
**Governing:** seldon AD-038-R42/R43 (project premises); seldon AD-036-R16/R17 (filings and returns); factory F-034 (what he says is a need with a disposition) and F-045 (grants). No new decision.
**Model:** primary
**Spend:** est. 0.55M tokens. Basis: AP-10 declared the grant premise and placed five statements. Reference class (factory `scripts/estimate.py --from-state`, 2026-11-29): build: 255 tasks, median 245k actual, 80th percentile 416k, template 550k.
**Network:** none
**Framework layer served (DN-005 §5 rule 1):** none (machine infrastructure).
**Exclusive:** yes (it changes `seldon.yaml`'s dispatch block, which every pass reads)
**Parts:** A 0.5, B 0.5.
**Premises:**
- premise: aacps-ai-policy's seldon sessions grant for this allowance week is not spent (FAC-30, F-045) | check: /opt/anaconda3/bin/python /Users/brock/GitHub/factory/scripts/cost_manager.py status --project aacps-ai-policy --unit seldon_sessions --stop-only | at: launch
- premise: the paths filing is on main | check: test -f cc_tasks/2026-11-29_filing_from_factory_the_hive_pair_and_grant_premise_use_python_and_factory_relative_paths.md

Glob and read every sibling `*aacps_ai_policys_four_open_filings_are_answered*ADDENDUM*.md`. Read each filing in full:
- `380fd425`: `cc_tasks/2026-11-27_filing_from_factory_declare_the_grant_premise_in_aacps_ai_policys_dispatch_block.md`. AP-10 declared the premise (its RESULT is on main), but its return closed only one of the two filings it answered. seldon filing `d1a92cfa` reports exactly this. Close it with `seldon cc return` naming AP-10's work, or with `seldon task withdraw` and the reason.
- `a40e3ae4`: `cc_tasks/2026-11-29_filing_from_factory_ap_strs_001_and_002_lead_their_notes_with_the_disposition_clause.md`
- `4ca46b7f`: `cc_tasks/2026-11-29_filing_from_factory_fac107_what_the_operator_said_here_that_nothing_cites.md`
- `e6e32291`: `cc_tasks/2026-11-29_filing_from_factory_the_hive_pair_and_grant_premise_use_python_and_factory_relative_paths.md`

## Part A: the needs and the statement

Answer `a40e3ae4`: AP-StRS-001 and AP-StRS-002 get their dispositions in seldon's typed fields
(`seldon req update --disposition ...`), and each note leads with its disposition clause. Answer `4ca46b7f`: the
statement gets a place, which is a need's source, a decision, a task or a recorded reason. File each return.

Acceptance:
- `check: sh -c "grep -q 'a40e3ae4' cc_tasks/*aacps_ai_policys_four_open_filings_are_answered*_RESULT.md"` passes.

## Part B: the dispatch block, and the filing AP-10 left open

Answer `e6e32291`: the hive pair and the grant premise in `seldon.yaml` use `{python}` and `../factory/...`. Confirm
with `seldon dispatch status` that the premise still evaluates. Then close `380fd425` as above.

Acceptance:
- `check: sh -c "grep -q '{python}' seldon.yaml"` passes.
- `check: sh -c "grep -q '380fd425' cc_tasks/*aacps_ai_policys_four_open_filings_are_answered*_RESULT.md"` passes.
