# AP-06: aacps-ai-policy declares the Hive in its dispatch block, answering factory's filing

**Status:** proposed
**Author:** factory coordinator, OODA-017 (factory task 9f86c82c), 2026-11-27.
**Repo:** aacps-ai-policy. L4: commit on the task branch; the dispatcher merges.
**Answers:** aacps-ai-policy:bce16d2c
**After:** none
**Model:** primary
**Spend:** est. 0.2M tokens. Basis: the filing estimates 0.1M (one configuration block and one `seldon dispatch
controls` run); seldon SEL-058 did the same block for seldon. Doubled for reading, the RESULT and the return.
**Network:** none beyond git.
**Framework layer served (DN-005 §5 rule 1):** none (machine infrastructure).
**Parts:** A 1.00.
**Premises:**
- premise: aacps-ai-policy's seldon sessions grant for this allowance week is not spent (FAC-30, F-045) | check: /opt/anaconda3/bin/python /Users/brock/GitHub/factory/scripts/cost_manager.py status --project aacps-ai-policy --unit seldon_sessions --stop-only | at: launch

## Why this task exists

AP-05 (task c61c89bb) finished at 2026-11-27T17:25Z and brought the project to the factory spec as far as this
repository can. Two threads remain open on this repository's record:

1. factory's filing `cc_tasks/2026-11-27_filing_from_factory_declare_the_hive_in_aacps_ai_policy_s_dispatch_blo.md`
   (task bce16d2c, factory FAC-41). A filing is a report and never a dispatch candidate (AD-036-R17), so nothing
   runs it until a task answers it. This task is that answer. seldon answered its copy the same way in SEL-058
   (`seldon/cc_tasks/2026-11-27_SEL-058_three_open_filings_from_hazbrief_and_factory_are_answered_RESULT.md`,
   section "For factory").
2. The graph's re-render after squiddy fixes SQ-151's schema drift (AP-03 RESULT, "squiddy (f5ad3cc4)"). That is
   **not** this task's: squiddy SQ-154 (task f4bf19cc) answers the filing and its `seldon cc return` carries the
   step (`squiddy init graphs/aacps-policy-dm --render`, then `--check`) into this repository.

Read first, in full: the filing above, and SEL-058's RESULT section "For factory".

## Part A: declare the Hive, then return to factory

1. Gate first: `grep -q "def mint" /Users/brock/GitHub/factory/scripts/hive.py`. If it fails, stop, write the RESULT
   saying so, and change nothing else. (At filing, 2026-11-27T17:40Z, it passed.)
2. Do the filing's Part A steps 2 to 4 exactly as written there: add the `hive:` block under `dispatch:` in
   `seldon.yaml` with a comment citing the filing (bce16d2c, factory FAC-41) and seldon AD-038-R43; remove a
   PostToolUse hook running `hive.py notices` from `.claude/settings.json` if one is there (say in the RESULT whether
   one was); run `seldon dispatch controls` and keep its output in the RESULT, with the guard's two plants on
   `~/.factory/hive/secrets` shown `held`. Parse `seldon.yaml` with `yaml.safe_load` before and after: the only
   change is the new `dispatch.hive` key.
3. Run the tests: `python -m pytest tests/ -q`.
4. Write the RESULT with a section headed exactly `## For factory`, with `**Title:** aacps-ai-policy declares the Hive
   in its dispatch block` and `**Nothing to build:** aacps-ai-policy did what the filing asked of its own repository;
   factory changes nothing.`, and the block as written. Commit it, then run `seldon cc return
   cc_tasks/2026-11-27_AP-06_aacps_ai_policy_declares_the_hive_in_its_dispatch_block_answering_factorys_filing.md`
   (AD-036-R18: the return goes to factory and closes bce16d2c). Record its output in the RESULT.

What NOT to do: do not copy the Hive client, the skill or any token into this repository; do not add the secrets path
to any other configuration; do not touch `graphs/aacps-policy-dm` (SQ-154's return carries that); do not author
requirements (the operator's needs, AP-05 "Not done").

Acceptance:
- `check: sh -c "grep -q 'hive.py mint' seldon.yaml"` passes.
- `check: seldon dispatch controls` passes.
- `check: sh -c "grep -q '^## For factory' cc_tasks/2026-11-27_AP-06_aacps_ai_policy_declares_the_hive_in_its_dispatch_block_answering_factorys_filing_RESULT.md"` passes.
