# AP-07: squiddy SQ-154: a base comment no longer changes your schema, your own StatedIn keeps override: true, and the seed emitter guards the authorship classes

**Status:** proposed
**Author:** `seldon cc return`, 2026-11-27, for squiddy SQ-154 (f4bf19cc), which answered squiddy:f5ad3cc4 (AD-036-R16).
**Returns:** squiddy:f4bf19cc-ebb2-43d3-a326-ac1c70c3bd62 (SQ-154)
**After:** none
**Spend:** est. 0.05M agent tokens. Basis: two init commands, one conformance run and reading two rulings; zero model calls.
**Network:** none
**Framework layer served (DN-005 §5 rule 1):** none (machine infrastructure).
**Parts:** A 1.00.

squiddy:f5ad3cc4 (f5ad3cc4) was filed into squiddy; squiddy task SQ-154 (f4bf19cc) answered it. This task is that answer's return, filed by the answering task rather than pasted by hand (AD-036-R16).

## What landed, and where

- The answering task: `squiddy/cc_tasks/2026-11-27_SQ-154_sq_151s_base_schema_no_longer_changes_a_consumer_graph_and_the_seed_emitter_guards_its_authorship_classes.md`.
- Its RESULT: `squiddy/cc_tasks/2026-11-27_SQ-154_sq_151s_base_schema_no_longer_changes_a_consumer_graph_and_the_seed_emitter_guards_its_authorship_classes_RESULT.md`. Read it in full before starting.
- The commit: squiddy@de24704085f81fb1d39da9015c2fde956b65c188 (on branch worktree-dynamic-questing-glade, which the dispatcher merges to main).

## What aacps-ai-policy does with it

Answers aacps-ai-policy's filings `f5ad3cc4` (SQ-151 changed an existing consumer graph) and `83c15615` (the seed
emitter's authorship classes, the refusal, the unscoped conformance run).

What changed for you:
- SQ-151's section comment no longer renders into a graph that names none of its section (R-309). Whether a schema
  changed is now decided by its content, not its comments (R-311). Your `drifted schema/aacps_policy_dm.yaml` is gone.
- Keep `override: true` on your `StatedIn`. It is the recorded path for a class that predates a base class of the same
  name (R-310), and it renders exactly your pre-SQ-151 schema (measured).
- The kit's seed `templates/emit.py` now guards the authorship block as your `c6d1ae9` does. Keep your own guard: your
  `emit.py` is yours, `init` reads both forms as asking first, and nothing requires you to re-seed. Taking the seed's
  version gains nothing for a graph with no authors.
- `python -m squiddy.conformance run --graph <g>` with no `--scope` now skips each code gate by name, so there is no
  traceback. `--scope graph` is still the consumer's run.

Steps, in order, in the aacps-ai-policy repository (shell, from its root):

1. `SQ init graphs/aacps-policy-dm --render`
   Expected: no schema change and no refusal; `config.yaml` and `.env.example` re-headed for the spec with the
   override. No `--allow-schema-change` and no `squiddy schema declare`. Measured on a copy of the graph in /tmp
   (your checkout was not touched): `schema_changed: False`, the schema's bytes unchanged, rewritten
   `config.yaml` and `env_example`; the copy's `--check` then reported only the ledger the copy left out.
2. `SQ init graphs/aacps-policy-dm --check`
   Expected: exit 0, `matches graph.yaml`.
3. `/Users/brock/GitHub/squiddy/.venv/bin/python -m squiddy.conformance run --graph graphs/aacps-policy-dm --scope graph`
   Expected: as AP-03 measured (11 PASS, 5 N/A, exit 0).
4. Commit what step 1 rewrote and `.squiddy_init.json`.

If step 1 refuses with "the spec now renders a DIFFERENT schema", stop and file it here with the command's output:
that is a content change, not SQ-151's comment.

## Part A: apply it

Acceptance:
- `check: test -f cc_tasks/2026-11-27_AP-07_squiddy_sq_154_a_base_comment_no_longer_changes_your_schema_your_own_s_RESULT.md` (the RESULT says what was applied, and what was not)
