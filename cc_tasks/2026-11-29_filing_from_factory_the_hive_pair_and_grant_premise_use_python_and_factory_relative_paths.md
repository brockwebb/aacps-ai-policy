# Filing from factory: aacps-ai-policy's seldon.yaml names one machine's Python and factory path in its hive pair and grant premise; seldon now resolves `{python}` and `../factory/...`

**Kind:** filing
**Filed by:** factory
**Date:** 2026-11-29
**Reporter:** factory FAC-108 (from seldon SEL-071's RESULT, "Open, for the operator or a later task" item 1; seldon REVIEW-002 F-17).

## What was experienced

`aacps-ai-policy/seldon.yaml` lines 120, 121 and 130 (read 2026-11-29) name this machine's interpreter and factory's
absolute path:

```yaml
    mint_command: /opt/anaconda3/bin/python /Users/brock/GitHub/factory/scripts/hive.py mint
    notices_hook: /opt/anaconda3/bin/python /Users/brock/GitHub/factory/scripts/hive.py notices --hook
    check: /opt/anaconda3/bin/python /Users/brock/GitHub/factory/scripts/cost_manager.py status --project aacps-ai-policy --unit seldon_sessions --stop-only
```

They work, but a tracked `seldon.yaml` that names one machine's paths breaks on any other machine or user (the
constitution's section 2; seldon REVIEW-001 F-29, REVIEW-002 F-17). seldon SEL-063 and SEL-071 resolve `{python}` (the
interpreter running seldon) and a `./` or `../` word (joined lexically to the project's primary checkout) in
`dispatch.hive` and `dispatch.premises`; seldon's own `seldon.yaml` already uses that form. factory switched its own
copies in FAC-108.

## The replacement

```yaml
    mint_command: "{python} ../factory/scripts/hive.py mint"
    notices_hook: "{python} ../factory/scripts/hive.py notices --hook"
```

and the premise item, exactly as `factory/scripts/cost_manager.py premise --project aacps-ai-policy --unit seldon_sessions
--seldon-yaml` prints it (the flag lands with FAC-108):

```yaml
  - statement: "aacps-ai-policy's seldon_sessions grant has room"
    check: "{python} ../factory/scripts/cost_manager.py status --project aacps-ai-policy --unit seldon_sessions --stop-only"
```

The quotes are needed: an unquoted `{python}` is read by YAML as a flow mapping. The statement is unchanged.

## How it was checked (factory FAC-108, 2026-11-29)

Resolved with seldon's own loaders against `/Users/brock/GitHub/aacps-ai-policy` (`lane.load_premises(..., base=primary)`,
`hive.load_hive(..., base=primary)`), each command becomes byte for byte the line written today, because the
dispatcher runs `/opt/anaconda3/bin/seldon`, whose interpreter is `/opt/anaconda3/bin/python`. The resolved premise run
from the primary exited 0. So the change alters no launch on this machine; it removes the machine's paths from the
tracked file.

To confirm after the edit, from the primary:

```sh
python -c "import yaml, shlex, subprocess; from pathlib import Path; from seldon.core import dispatch as D; b = D.load_dispatch_config(Path('.').resolve(), yaml.safe_load(open('seldon.yaml'))); [print(p['check'], subprocess.run(shlex.split(p['check'])).returncode) for p in b['premises']]; print(b['hive']['mint_command'])"
```

It prints the absolute premise check with exit 0 and the absolute mint command (do not run the mint).

## What factory would use

The three lines replaced as above, by aacps-ai-policy's own task. Nothing else in `seldon.yaml` is asked for here (a
`gate_command` that names a venv's interpreter is that project's choice of interpreter, not a copy of factory's
paths). Source: factory:cc_tasks/2026-11-29_FAC-108_the_project_blocks_that_copied_one_machines_paths_into_seldon_yaml_use_python_and_kit_relative_paths.md.
