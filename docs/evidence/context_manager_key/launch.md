# AP-14: aacps-ai-policy's recall.context_command read back, and one launch's call

Run 2026-12-18T03:21:09Z from the AP-14 worktree with
`/opt/anaconda3/bin/python docs/evidence/context_manager_key/read_back.py` (this directory; a copy of factory's
`docs/evidence/context_manager_factory_key/read_back.py` with the task file changed), which loads aacps-ai-policy's
`seldon.yaml` with seldon's loader (`seldon.config.load_project_config`, the live seldon checkout at
`/Users/brock/GitHub/seldon`), calls `seldon.core.recall.context_settings` on it, then `context_launch` once on AP-14's
own task file with `session_log_dir` = `docs/evidence/context_manager_key/run/`. The record below is
`context_event_fields` of that call, what `dispatch_launched.context` would carry.

## Settings read

- `command`: `/opt/anaconda3/bin/python /Users/brock/GitHub/factory/scripts/context_manager.py launch`
- `timeout_s`: 30.0
- repository (as `seldon.core.qc.repository_name` names it): `aacps-ai-policy`

## The launch's call

- exit: 0
- seconds (`wall_s`): 13.819
- `source_ids`: none (empty list)
- sections' headings: none (no section)
- `reader_command`: `/opt/anaconda3/bin/python /Users/brock/GitHub/factory/scripts/context_manager_reader.py --index <run>/context_index.json --pushes <run>/context_pushes.jsonl`
- `index`: written, `run/context_index.json`, `keys: {}`, events `PostToolUseFailure`, `min_error_chars` 16,
  `repository: aacps-ai-policy`.
- error: none.

## Why no section

The unit gives a section only when it selects a lesson whose scope holds the launching repository. A read of the unit's
pool right after the run (`context_manager.read_lessons(context_manager.load_config())`, from factory's primary checkout)
held 4 lessons, seldon:LESSON-001 to 004, each scoped `('seldon',)`. No lesson is scoped to aacps-ai-policy, so nothing
is selected and the index has no keys, as the task expected. No fault in the unit was found.

## Timing

13.8 s, against factory FAC-431's 10.2 s, FAC-426's 8.5 s and SEL-246's 8.6 s. That is inside the 30 s timeout with
about 2.2 times headroom. The timeout was not changed. The cause of the 3.6 s over factory's run was not measured. One run is
one reading; it is not a basis for changing the timeout.
