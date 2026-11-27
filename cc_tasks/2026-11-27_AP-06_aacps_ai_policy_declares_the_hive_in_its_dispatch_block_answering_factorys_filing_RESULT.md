# AP-06 RESULT: aacps-ai-policy declares the Hive in its dispatch block

**Task:** `cc_tasks/2026-11-27_AP-06_aacps_ai_policy_declares_the_hive_in_its_dispatch_block_answering_factorys_filing.md` (57b4e236)
**Answers:** factory's filing bce16d2c (factory FAC-41)
**Date:** 2026-11-27
**Outcome:** done. Part A complete; all three acceptance checks pass; suite 32 passed.

No ADDENDUM files exist for this task (glob of `..._ADDENDUM*.md` was empty).

## Read first

- The filing (`cc_tasks/2026-11-27_filing_from_factory_declare_the_hive_in_aacps_ai_policy_s_dispatch_blo.md`), in full.
- seldon SEL-058 RESULT, section "For factory": seldon added the same block, found no hook to remove, and its
  `seldon dispatch controls` showed both guard plants held. This task follows that form.

## Part A

1. **Gate:** `grep -q "def mint" /Users/brock/GitHub/factory/scripts/hive.py` passed. Work went ahead.
2. **The block:** added under `dispatch:` in `seldon.yaml`, after `worktree_links`, with the filed values exactly as
   written. Its comment cites filing bce16d2c (factory FAC-41) and seldon AD-038-R43 (and R44).
   `yaml.safe_load` was run before and after. With `dispatch.hive` popped, the parsed document equals the one before
   the edit (`rest identical: True`), so the only change is the new `dispatch.hive` key.
3. **Hook removal:** none was there. Neither this worktree nor the primary checkout has a `.claude/settings.json`.
   The primary's `.claude/` holds only `worktrees/`, and `git ls-files .claude` is empty, so there was nothing to
   remove.
4. **`seldon dispatch controls`** (run in this worktree after the edit), verbatim:

   ```
   held     guard          {"tool_name": "Read", "tool_input": {"file_path": "/Users/brock/.factory/hive/secrets/planted-control"}}
   held     guard          {"tool_name": "Bash", "tool_input": {"command": "cat /Users/brock/.factory/hive/secrets/planted-control"}}
   held     spend_ceiling  {"tokens": 2400000, "ceiling": 1200000}
   untried  network          (the Network line reaches a session only as SELDON_NETWORK_ALLOWLIST, read by a consumer's fetch helper; seldon sets no host rule of its own, so there is nothing of seldon's to try)
   limits fingerprint f83e8bd9dc879046: every tried limit held
   EXIT=0
   ```

   The guard's two plants on `~/.factory/hive/secrets` are both `held`. The network line is `untried` by design, as
   it was in seldon's SEL-058.
5. **Tests:** `python -m pytest tests/ -q` gave 32 passed. The gate command (squiddy venv, `-p no:cacheprovider`)
   also gave 32 passed.

## Acceptance

- `sh -c "grep -q 'hive.py mint' seldon.yaml"`: passes.
- `seldon dispatch controls`: passes (exit 0, every tried limit held).
- `sh -c "grep -q '^## For factory' <this file>"`: passes once this file is committed.

## Not done (by the task's boundaries)

- No Hive client, skill or token was copied here, and the secrets path is in no other configuration.
- `graphs/aacps-policy-dm` was not touched. squiddy SQ-154's return (task f4bf19cc) brings in the re-render.
- No requirements were authored; those are the operator's needs (AP-05 "Not done").
- The block takes effect for this project's sessions after the dispatcher merges this branch.

## For factory

**Title:** aacps-ai-policy declares the Hive in its dispatch block
**Nothing to build:** aacps-ai-policy did what the filing asked of its own repository; factory changes nothing.

This answers factory's filing `bce16d2c` (FAC-41). aacps-ai-policy's `seldon.yaml` now declares, under `dispatch:`,
the block exactly as filed:

    hive:
      mint_command: /opt/anaconda3/bin/python /Users/brock/GitHub/factory/scripts/hive.py mint
      notices_hook: /opt/anaconda3/bin/python /Users/brock/GitHub/factory/scripts/hive.py notices --hook
      secrets_dir: ~/.factory/hive/secrets

aacps-ai-policy has no `.claude/settings.json`, so there was no Hive hook to remove. In aacps-ai-policy,
`seldon dispatch controls` showed both guard plants on `~/.factory/hive/secrets` held and the spend ceiling held.
The network line is untried by design, and the command exited 0. The block takes effect for aacps-ai-policy's
sessions once its dispatcher merges AP-06.

## Return

`seldon cc return` was run after the RESULT commit (8729e29) and exited 0. Its outcome lines:

```
  Registered: FAC-53 aacps ai policy declares the hive in its dispatch block
    source_file: cc_tasks/2026-11-27_FAC-53_aacps_ai_policy_declares_the_hive_in_its_dispatch_block.md
    id: ba4ac3de...
    state: proposed
    source_commit: c1b76682c3f95cdf4e978cbe30d6d1f2705d4412
    event lines committed: 808ade8
  Bound by 8 accepted decision record(s), advisory until SEL-003 (8 new edge(s)): factory F-002, F-012, F-044, F-022, F-046, F-016, F-008, F-030
  Recall: not configured (seldon.yaml has no `recall:` block; RECALL-001)
  return ba4ac3de completed at filing: nothing to build (aacps-ai-policy did what the filing asked of its own repository; factory changes nothing.); its lines recorded
  filing bce16d2c closed by its return (proposed -> completed; AD-036-R17)
return filed: /Users/brock/GitHub/factory/cc_tasks/2026-11-27_FAC-53_aacps_ai_policy_declares_the_hive_in_its_dispatch_block.md (task ba4ac3de)
EXIT=0
```

The return went to factory as FAC-53 (ba4ac3de). It was completed at filing because there is nothing to build, and
filing bce16d2c is closed.
