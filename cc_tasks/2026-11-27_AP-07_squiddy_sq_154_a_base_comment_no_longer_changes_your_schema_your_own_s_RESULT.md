# RESULT: AP-07, squiddy SQ-154 applied to graphs/aacps-policy-dm

**Date:** 2026-11-27. **Branch:** `worktree-rustling-meandering-valiant`. **Status:** Part A done. All four steps ran
as the return said they would, with no refusal and no schema change.
**Addenda read:** none exist (`ls cc_tasks | grep AP-07` lists only the task file).
**Spend:** zero model calls. Agent tokens were 59,633 at the Part A boundary (`seldon dispatch part-complete`), about
20% over the 0.05M estimate. Most of the excess came from reading SQ-154's full RESULT and from the extra unscoped
conformance run.
**Network:** none.

## Precondition

SQ-154 is on squiddy main. Its commits were rebased on merge, so `de247040` itself is not an ancestor of main, but
`382d658d` (its return record) is in `main`'s log, and `squiddy/init.py` on main defines `section_comments` (R-309) and
`schema_identity` (R-311). The kit was run from the primary checkout `/Users/brock/GitHub/squiddy` (on `main`, `2c23e217`),
so the core import path is the primary's, not a worktree's.

Pre-check, before rendering (`squiddy init graphs/aacps-policy-dm --check`): exit 1, with only `stale-spec graph.yaml`
and `kit-changed squiddy/schema/base.yaml`. The `drifted schema/aacps_policy_dm.yaml` finding that f5ad3cc4 reported is
gone, as SQ-154's after-table predicted.

## Steps

1. `squiddy init graphs/aacps-policy-dm --render`: exit 0. It rewrote `config.yaml` and `.env.example` (each changed only
   in its spec-sha256 header line) and did not touch the ledger, manifest, emitter or schema. `.squiddy_init.json` now
   records `schema_changed: false`. The schema hash `4b476041…` and epoch `0.1.0+2be37bcfe547` are unchanged. The spec
   sha256 is now `69d26c13…`, base `2912be3c…` and emitter template `428b96f8…`. The `rendered.artifacts` list no longer
   names `.gitignore`, because this render did not rewrite it (the file itself is unchanged). I used no
   `--allow-schema-change` and no `schema declare`.
2. `squiddy init graphs/aacps-policy-dm --check`: exit 0, `matches graph.yaml (spec sha256 69d26c137ad5)`.
3. `python -m squiddy.conformance run --graph graphs/aacps-policy-dm --scope graph`: exit 0, **11 PASS, 7 N/A, 0 FAIL**.
   AP-03 measured 5 N/A. The two extra N/A are gates the kit has added since then, and neither applies here:
   `41 rows_layer_current` (no `rows:` declared, DN-050 ADDENDUM 02 R-294) and `42 passages_grounded` (no `Passage`
   in the schema, R-295). The 11 PASS are the same gates as before. `verb_reads_match_schema` still lists unbuilt-layer
   reads as `reported`, as before.
4. Committed the rewritten `config.yaml`, `.env.example` and `.squiddy_init.json` together with this RESULT.

Extra check (not asked for): an unscoped `python -m squiddy.conformance run --graph graphs/aacps-policy-dm` now exits 0
with 25 code gates `[SKIPPED]` by name and no traceback. That confirms 83c15615 item 2 is fixed from this side.

## Applied, and not applied

- Applied: the re-render (steps 1 and 4).
- Kept as the return advised: `override: true` on `StatedIn` in `graph.yaml` (R-310) and our own guarded `emit.py`
  (`c6d1ae9`). I did not re-seed the emitter, because a graph with no authors gains nothing from the seed's version.
- Nothing filed back to squiddy: step 1 did not refuse, so there is no content change to report.
