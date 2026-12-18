# RESULT: AP-14, aacps-ai-policy's launches call the context manager

Key set: `seldon.yaml` `recall.context_command: /opt/anaconda3/bin/python /Users/brock/GitHub/factory/scripts/context_manager.py launch`, `recall.context_timeout_s: 30`.
Launch: exit 0, 13.819 s, source ids none, no section (no lesson in the pool is scoped to aacps-ai-policy).
Recall used: none

## Part A

1. Read seldon's entry (`../seldon/seldon.yaml` lines 1058-1065), `context_settings` in `../seldon/seldon/core/recall.py`,
   factory's entry (`../factory/seldon.yaml` `recall:` block, FAC-431) and aacps-ai-policy's own `recall:` block (a
   `ref:` to seldon's, plus `served:`).
2. Added `context_command` and `context_timeout_s` beside the `ref:` in aacps-ai-policy's own `recall:` block, with the
   same command line as seldon's and factory's and a comment citing DN-029 section 2, SEL-246, FAC-431 and the timeout's
   basis (FAC-426 8.5 s, SEL-246 8.6 s). No other key changed, and `dispatch:` was not touched.
3. Read the key back with `docs/evidence/context_manager_key/read_back.py` (a copy of factory's script with the task file
   changed). `context_settings` returned the command with `timeout_s` 30.0. `context_launch` on this task's file returned
   exit 0 in 13.819 s, with empty `source_ids` and no sections. The index was written to
   `docs/evidence/context_manager_key/run/context_index.json` with `keys: {}`. The unit's pool held 4 lessons, all scoped
   `('seldon',)`, so having no section is the expected result. The record is in `docs/evidence/context_manager_key/launch.md`.

Acceptance:
- `test -f docs/evidence/context_manager_key/launch.md`: passes.
- `grep -q "context_command:" seldon.yaml`: passes.

## For factory's check-in

No fault was found in the unit. The call took 13.8 s, compared with FAC-431's 10.2 s. That is inside the 30 s timeout,
and the timeout was not changed. The cause of the difference was not measured.

## Recall

The two hits did not change the approach. AP-13 was a .gitignore rule. AP-10 changed `seldon.yaml`, but in a different
block.
