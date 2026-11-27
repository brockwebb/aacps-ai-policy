# AP-03: the project and its graph are brought to the factory spec

**Status:** proposed
**Author:** the factory coordinator (FCT-7, a Desktop session), 2026-11-27 06:20 EST.
**Repo:** aacps-ai-policy only. seldon and squiddy are called, never written. L4: commit on the task branch; the dispatcher merges.
**After:** none
**Governing:** seldon AD-033 (the decision register), AD-036 (the prior-art block), AD-013 (requirements projections); squiddy DN-056 R-250 (the ignore rules a graph carries) and the manifest specification with `squiddy manifest validate` (SQ-149); factory F-033 (a component is at spec when its installed and operating checks pass) and F-041 (visibility is not changed: this repository is public and stays as it is).
**What is known (read first):** `cc_tasks/2026-11-26_filing_from_factory_spec_check_found_components_not_at_spec.md` in this repository, and the newest run under `/Users/brock/GitHub/factory/docs/spec_check/`. On 2026-11-26 this project had: no `prior_art:` block (CRITICAL); no decision register declared; no `docs.projections`; `seldon.yaml` missing blocks `seldon project new` now writes; `graphs/aacps-policy-dm` missing its `.gitignore`.
**Model:** primary
**Spend:** est. 0.5M tokens. Basis: configuration and one adoption; no extraction, zero pipeline model calls.
**Network:** none
**Framework layer served (DN-005 §5 rule 1):** none (machine infrastructure).
**Exclusive:** yes
**Parts:** A 1.
**Premises:**
- premise: the spec-check filing is here | check: test -f cc_tasks/2026-11-26_filing_from_factory_spec_check_found_components_not_at_spec.md

## Part A: at spec

1. Fix each finding by the tool's own command (`seldon project` and `squiddy init` paths; re-render, never hand-edit a generated file). Where a tool has no command for it, do not hand-build: file to that tool's repository what was experienced.
2. Run `squiddy manifest validate` and conformance on the graph; fix what is this project's, list what is the kit's.
3. Run `/opt/anaconda3/bin/python /Users/brock/GitHub/factory/scripts/spec_check.py` for this repository (read its `--help` for the selector) and put the before and after cells in the RESULT. Nothing about the corpus, its scope or its visibility changes.
4. `seldon cc return` for the filing if this answers it. RESULT at `cc_tasks/2026-11-27_AP-03_the_project_and_its_graph_are_brought_to_the_factory_spec_RESULT.md` (the full stem).

Acceptance:
- `check: sh -c "grep -q '^prior_art:' seldon.yaml"` passes.
