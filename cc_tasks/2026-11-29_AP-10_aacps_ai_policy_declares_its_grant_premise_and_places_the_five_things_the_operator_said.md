# AP-10: aacps-ai-policy declares its grant premise and places the five things the operator said that nothing cites

**Status:** proposed
**Author:** the factory coordinator (factory FAC-85, `factory/cc_tasks/2026-11-29_FAC-85_the_weeks_allowance_is_used_in_full_by_tuesday_noon_on_work_worth_having_filed_across_the_repositories.md`; F-044, DN-003), 2026-11-29. The project's two open filings, both factory's.
**Governing:** seldon AD-038-R42/R43 (project premises); seldon AD-036-R16/R17 (filings and returns); factory F-034 (what he says is a need with a disposition) and F-045 (grants). No new decision.
**Model:** primary
**Spend:** est. 0.55M tokens. Basis: squiddy SQ-155 Part A declared two dispatch blocks for under 0.18M; FAC-62's placement of statements ran about 0.3M for twenty; five here. Reference class (`scripts/estimate.py`, 2026-11-29): build: 255 tasks, median 245k actual, 80th percentile 416k, template 550k.
**Network:** none
**Framework layer served (DN-005 §5 rule 1):** none (machine infrastructure).
**Exclusive:** yes (it changes `seldon.yaml`'s dispatch block, which every pass reads)
**Parts:** A 0.4, B 0.6.
**Premises:**
- premise: aacps-ai-policy's seldon sessions grant for this allowance week is not spent (FAC-30, F-045) | check: /opt/anaconda3/bin/python /Users/brock/GitHub/factory/scripts/cost_manager.py status --project aacps-ai-policy --unit seldon_sessions --stop-only | at: launch
- premise: the grant-premise filing is on main | check: test -f cc_tasks/2026-11-27_filing_from_factory_declare_the_grant_premise_in_aacps_ai_policys_dispatch_block.md

Glob and read every sibling `*declares_its_grant_premise_and_places_the_five_things*ADDENDUM*.md`.

## Part A: the grant premise

Do factory `380fd425` (`cc_tasks/2026-11-27_filing_from_factory_declare_the_grant_premise_in_aacps_ai_policys_dispatch_block.md`) exactly as filed: its steps, its "What NOT to do" and its checks. Put the `seldon dispatch controls` output and the premise check's output and exit code in the RESULT.

Acceptance:
- `check: sh -c "grep -q 'cost_manager.py status --project aacps-ai-policy --unit seldon_sessions' seldon.yaml"` passes.

## Part B: the five statements, and the return

Place each of factory `1625fd48`'s five statements (`cc_tasks/2026-11-27_filing_from_factory_fac62_what_the_operator_said_here_that_nothing_cites.md`) as that filing asks: a need's source, a decision, a task, or a recorded reason. Write the RESULT with `## For the consumer`, then one `seldon cc return` for both filings.

Acceptance:
- `check: sh -c "grep -q '^## For the consumer' cc_tasks/*declares_its_grant_premise_and_places_the_five_things*_RESULT.md"` passes.
