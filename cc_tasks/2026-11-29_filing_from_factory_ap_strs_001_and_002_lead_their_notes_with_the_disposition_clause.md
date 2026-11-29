# Filing from factory: AP-StRS-001 and AP-StRS-002 lead their notes with the disposition clause, so the needs check reads them

**Kind:** filing
**Filed by:** factory
**Date:** 2026-11-29
**Reporter:** factory OODA-076, from factory FAC-91R's RESULT ("A defect in FAC-91's page code, found on the live record and fixed"); factory DN-002 Decision 2.
**Spend:** est. 0.1M tokens. Basis: two note edits through seldon and one render; no model calls of its own.
**Network:** none

## What the record shows

factory DN-002 Decision 2 (`factory/docs/design/2026-11-26_DN-002_what_the_operator_says_is_a_need_with_a_disposition.md`)
says the disposition is the **first** clause of a need's `note`. factory's `scripts/needs_check.py`
`parse_disposition` reads it with an anchored match (`disposition:` at the start of the note), and factory's
never-built page reads aacps-ai-policy's needs through it.

AP-10 recorded `AP-StRS-001` and `AP-StRS-002` as `undecided` (correctly; its RESULT says why), but both notes put the
reason first and the clause last: "Comment drafting was Desktop's ... (AP-10).; disposition: undecided". So the check
reads **no disposition** for either. factory FAC-91R worked around it on its page ("as returned, its graph's note
names no disposition"); the record itself is still malformed. Every one of factory's 77 need notes leads with the
clause, for example `disposition: deferred; reason: ...; ends: ...`.

Nothing was written into aacps-ai-policy's tree.

## Part A: put the clause first

1. For each of `AP-StRS-001` and `AP-StRS-002`, rewrite the note through seldon (not by hand-editing the projection) as
   `disposition: undecided; reason: <the present reason text, unchanged>`. Keep the disposition `undecided`; this
   filing does not decide the comment question.
2. Regenerate `docs/se/strs.md` (`seldon docs generate requirements`) and commit.
3. Return to factory with `seldon cc return --answers aacps-ai-policy:<this filing's stem>`.

Acceptance:
- `check: test "$(grep -cE '^\| AP-StRS-00[12] .*\| proposed: disposition: undecided' docs/se/strs.md)" -eq 2` passes.

## What NOT to do

- Do not change either need's disposition, statement or sources.
- Do not draft, send or decide anything about the public comment: that is the operator's.
