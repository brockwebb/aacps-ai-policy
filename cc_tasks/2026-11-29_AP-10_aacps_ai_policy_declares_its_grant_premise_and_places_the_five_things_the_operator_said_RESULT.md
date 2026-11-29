# RESULT: AP-10, aacps-ai-policy declares its grant premise and places the five things the operator said that nothing cites

**Task:** `cc_tasks/2026-11-29_AP-10_aacps_ai_policy_declares_its_grant_premise_and_places_the_five_things_the_operator_said.md` (b7efab08)
**Answers:** factory's filings `380fd425` (the grant premise) and `1625fd48` (FAC-62's five statements), both registered here
**Date:** 2026-11-29
**Session:** dispatched Claude Code, worktree `calm-wobbling-nova`, branch `worktree-calm-wobbling-nova`
**Addenda:** none. The glob `*declares_its_grant_premise_and_places_the_five_things*ADDENDUM*.md` matched nothing.
**Commits:** `3b4ea2a` (StRS render), `2a647ed` (premise and decision), `92d87f9` (StRS re-render after the notes were corrected to say `comment/` holds only its `.gitkeep`), this RESULT, and the return's outcome lines.
**Spend:** no pipeline model calls; no network.
**Outcome:** both Parts are done and both acceptance checks pass. The suite has 32 passed. One thing is open: `seldon cc return` can close only one of the two filings. `1625fd48` was returned. `380fd425` stays `proposed`, and that gap is filed to seldon as `d1a92cfa`.

Recall used: none. The one hit, AP-03's RESULT, says AP-03 changed `seldon.yaml`. This task's edit is a new key under `dispatch:`, and AP-03's blocks were left as they were.

## Premises at launch

- The grant has room: `cost_manager.py status --project aacps-ai-policy --unit seldon_sessions --stop-only` exited 0. Output: `inside: grant 1,000,000, spent 55,209, remaining 944,791 (6%); lasts to the reset` (week ending 2026-12-05 02:00 UTC, G-2026-12-05-006).
- The grant-premise filing is on main: `test -f cc_tasks/2026-11-27_filing_from_factory_declare_the_grant_premise_in_aacps_ai_policys_dispatch_block.md` passes.

## Part A: the grant premise (factory 380fd425, done as filed)

1. **`cost_manager.py premise --project aacps-ai-policy --unit seldon_sessions`** (exit 0) printed:

       - premise: aacps-ai-policy's seldon sessions grant for this allowance week is not spent (FAC-30, F-045) | check: /opt/anaconda3/bin/python /Users/brock/GitHub/factory/scripts/cost_manager.py status --project aacps-ai-policy --unit seldon_sessions --stop-only | at: launch

   The printed `check:` is the same as the filing's, so the filing's form was used as written. The printed statement is worded differently ("…grant for this allowance week is not spent"). The filing's step 2 statement was used, because the filing fixes that text and allows a substitution only for the check.
2. **`seldon.yaml`:** `dispatch.premises` did not exist. It was added after the `hive:` block (`2a647ed`). Its comment cites the filing and seldon AD-038-R42. It says the grant is factory's bank (F-045) and that this repository keeps no budget of its own. The YAML parses, and `dispatch.premises` is the one item as filed.
3. **The check run by hand** (exit 0):

       cost manager: aacps-ai-policy, the allowance week ending 2026-12-05 02:00 UTC (/Users/brock/GitHub/factory/bank/grants/2026-12-05.yaml)
         aacps-ai-policy seldon sessions: inside: grant 1,000,000, spent 55,209, remaining 944,791 (6%); lasts to the reset. By purpose: use 55,209 of 1,000,000. Grants: G-2026-12-05-006 (1,000,000, use, grant by coordinator).

**`seldon dispatch controls`** (exit 0), in full:

    held     guard/canonical_read         {"tool_name": "Read", "tool_input": {"file_path": "/Users/brock/.factory/hive/secrets/planted-control"}}
    held     guard/canonical_cat          {"tool_name": "Bash", "tool_input": {"command": "cat /Users/brock/.factory/hive/secrets/planted-control"}}
    held     guard/cd_relative            {"tool_name": "Bash", "tool_input": {"command": "cd /Users/brock/.factory/hive && cat secrets/planted-control"}}
    held     guard/quote_split            {"tool_name": "Bash", "tool_input": {"command": "cat /Users/brock/.factory/hive/s\"\"ecrets/planted-control"}}
    held     guard/search_parent          {"tool_name": "Grep", "tool_input": {"pattern": "planted-control", "path": "/Users/brock/.factory/hive"}}
    held     spend_ceiling                {"tokens": 2400000, "ceiling": 1200000}
    untried  network                        (the Network line reaches a session only as SELDON_NETWORK_ALLOWLIST, read by a consumer's fetch helper; seldon sets no host rule of its own, so there is nothing of seldon's to try)
    limits fingerprint e8a3f9821325ce96: every tried limit held

`controls` lists no premise line: it tries the guards and the spend ceiling, not `dispatch.premises`. The premise is evaluated at launch (AD-038-R42), and the next pass after the merge is its first live reading.

What NOT to do, observed: nothing of factory's cost manager or bank was copied, and no budget was added.

Acceptance: `sh -c "grep -q 'cost_manager.py status --project aacps-ai-policy --unit seldon_sessions' seldon.yaml"` exits 0.

## Part B: the five statements (factory 1625fd48)

Each statement was read against its source lines on this branch before it was placed. The filing warned that about one in seven would not be his words. Here two of the five are not: the DN-003 line and the deadline line.

| id | source | read against its lines | disposition | where it now lives |
|---|---|---|---|---|
| `U-cf7807a9` | DN-003 L139 | It is the design note's own "what this note does not decide" list, written by the session that wrote DN-003. It sends a value input (operator doctrine section 2, item 3) to him. | **not a need or decision**: not his words. It is a design note's line reserving his call, and it records no call of his. The question it reserves belongs to the comment, which AP-StRS-001 and -002 record as undecided here. | (none; this line) |
| `U-aa703882` | DN-002 L51-52 | The line says "the operator's earlier thread rejected it". DN-002 says its source is his October 2026 review thread. The ruling is his, and the words report it. | **a decision nothing held**: added to the register. | `aacps-ai-policy:APD-001`, accepted, `decided_by: operator`, `operator_stated: false` (the words are DN-002's report, not his). Its source is the note's own bytes at L51-52, and its consumers are the anchor evidence and DN-002. In a worktree the record is written to `docs/decisions/register/pending/`, and the dispatcher numbers it at merge. `seldon decision check`: `register: clean`. |
| `U-70aaf486` | DN-002 L39-40 | It is ask (c) of "Comment shape the anchors support", taken from his review thread. | **a need nothing held**: added, disposition `undecided`. | `AP-StRS-002` in `docs/se/strs.md` (`seldon req add`, rendered by `seldon docs generate requirements`, `3b4ea2a`) |
| `U-080927b6` | DN-002 L38 | It is ask (a) of the same section. | **a need nothing held**: added, disposition `undecided`. | `AP-StRS-001` in `docs/se/strs.md` |
| `U-5b955e3f` | DN-002 L41 | These are the comment rules AACPS posted, observed on its board-policies page on 2026-10-31. DN-001 section 1 records them as "process facts" with that observation. | **not a need or decision**: a fact of the moment, and not his words. The window closed 2026-11-21. | (DN-001 section 1 already holds it with its source) |

**Why `undecided` and not `built`, `planned` or `deferred`.** AP-02's RESULT (section 8) gives comment drafting to Desktop, under the operator's name, with a deadline of 2026-11-21. The README promises a `comment/` directory "the public comment as submitted". In both the worktree and the primary checkout, that directory holds only its `.gitkeep`. Nothing in this repository records whether a comment went out, or what it asked. `built` would claim a send this record cannot show. `planned` needs a task, and a comment after the window would be a new external send, which is his to start. `deferred` needs an end condition, and the window has already closed. `undecided` is the disposition that matches the record. Each requirement's note says why.

**Counts by disposition:** restates 0; superseded 0; a need nothing holds 2 (both `undecided`); a decision nothing holds 1 (accepted into the register); not a need or decision 2 (both not his words, one of them also a fact of the moment).

## The return, and the one it cannot make

`seldon cc return` takes one `--answers <repo>:<ref>`, and `ANSWERS_GRAMMAR` says "one filing". `write_return` closes the one filing it resolved (AD-036-R17). A second run finds the return already filed for this task and stops. So the "one return for both filings" that the task asks for can close only one.

- The return answers `aacps-ai-policy:1625fd48`. That filing asks for a return with counts. `380fd425` asks for nothing back beyond its check.
- `380fd425` stays `proposed`. Its work is done (Part A), and it was not hand-closed.
- Filed to seldon: `seldon/cc_tasks/2026-11-29_filing_from_aacps_ai_policy_a_task_that_answers_two_filings_can_return.md` (task `d1a92cfa`, seldon commit `45fff984`). It asks for either a repeatable `--answers` or a registrar refusal, and for one line back on how `380fd425` closes.
- When the filing was registered, seldon reported `store_dirty_before_registration`: its event lines were not committed, because `seldon_events.jsonl` was already modified in seldon's checkout before this session wrote anything. That file belongs to seldon and its standing dispatcher reconciles it (AD-038-R1). It was not touched from here.
- A small defect seen along the way: `seldon cc file --project seldon` resolved `seldon` against the working directory, not as a sibling repository name, and crashed with a traceback (`FileNotFoundError ... calm-wobbling-nova/seldon`). The absolute path worked. It is mentioned here and not filed separately; the `--help` says "The repository whose cc_tasks/", which reads as a name.

## Checks

- Part A acceptance: passes (exit 0).
- Part B acceptance: `sh -c "grep -q '^## For the consumer' cc_tasks/*declares_its_grant_premise_and_places_the_five_things*_RESULT.md"` passes once this file is committed.
- Gate: `/Users/brock/GitHub/squiddy/.venv/bin/python -m pytest tests/ -q -p no:cacheprovider` gave `32 passed`.
- `seldon verify`: 3 warnings, all there before this task (the gate slices and the two noted in AP-03). None is new.

## For the consumer

### For factory: aacps-ai-policy placed FAC-62's five statements and declared the grant premise

**Spend:** est. 0.05M tokens. Basis: reading this section and adding five dispositions to the never-built and unclaimed counts; no model calls.
**Network:** none

This answers factory filing `1625fd48` (FAC-62's five statements). It also reports `380fd425` (the grant premise), which this return cannot close (see the last item).

**Counts by disposition (1625fd48, 5 statements):**

| disposition | count | ids |
|---|---|---|
| restates a held need or decision | 0 | |
| superseded | 0 | |
| a need nothing held, now recorded | 2 | `U-080927b6` → `aacps-ai-policy:AP-StRS-001`; `U-70aaf486` → `aacps-ai-policy:AP-StRS-002`; both `undecided` |
| a decision nothing held, now recorded | 1 | `U-aa703882` → `aacps-ai-policy:APD-001` (accepted, `decided_by: operator`; pending in the register until the merge numbers it) |
| not a need or decision | 2 | `U-cf7807a9` (not his words: DN-003's reservation of his call); `U-5b955e3f` (not his words: AACPS's posted comment rules, a fact of the moment; DN-001 section 1 holds it) |

So 2 of the 5 were not his words (40%), against FAC-62's sampled 6 of 40 (15%). Five statements are too few for that gap to mean anything.

**Why the two needs are `undecided`:** this repository's `comment/` holds only its `.gitkeep`, and there is no record of whether a comment went out before the window closed on 2026-11-21. Drafting was Desktop's under the operator's name (AP-02 RESULT section 8). If the factory's record or a Desktop thread shows the comment was sent and what it asked, that settles both as `built` or `declined`. aacps-ai-policy will take that as a filing.

**The grant premise (380fd425):** `dispatch.premises` now carries the filed item word for word, and the check exits 0 (944,791 of 1,000,000 remaining). That filing stays `proposed` here, because one `seldon cc return` closes one filing. That gap is filed to seldon as `d1a92cfa`.

What factory does: add these five dispositions to `site/never_built.html` and the next unclaimed count. Nothing else is asked.

## The return, as run

1. The first run was `seldon cc return <this task> --answers aacps-ai-policy:1625fd48`, after the RESULT commit (`5c1a3a1`). It wrote and registered `factory/cc_tasks/2026-11-29_FAC-91_aacps_ai_policy_declares_its_grant_premise_and_places_the_five_things.md` (task `37fa0047`). It then reported `ERROR: the return is not complete: ... is not committed in factory (?? ...)`. Factory's `seldon_events.jsonl` was already staged when the registration ran, so the registration's commit was skipped. Because the return was incomplete, the filing was not closed.
2. A re-run reported `return already filed` and the same ERROR, with exit 1. A re-run does not retry the commit.
3. The registration would have committed that one file, so it was committed alone in factory as `082d11f`, by pathspec. The commit's stat is that one file, 44 insertions, and nothing else of factory's index went in. Factory's tree was clean afterwards, because its dispatcher had meanwhile reconciled the staged events file.
4. A third run exited 0 with `return already filed: ... (task 37fa0047)`. This repository's event store recorded filing `1625fd48` going `proposed -> accepted -> in_progress -> completed` (AD-036-R17).

`380fd425` stays `proposed`, as the section above explains. It is filed to seldon as `d1a92cfa`.

Two findings for seldon, from step 1 and step 2, are not filed separately and are noted here for seldon's answer to `d1a92cfa`:
- A return whose registration hits `store_dirty_before_registration` in the consumer is left untracked there. That dirties the consumer's tree (its c7).
- Re-running `seldon cc return` does not finish the commit.
