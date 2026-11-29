<!-- seldon:projection-revision 9f33cc4cc6cd1525 (the tables and counts between seldon:projection markers are rendered from the graph by `seldon docs generate requirements`; change a requirement with `seldon req`, not here; AD-013-R2) -->
# Stakeholder requirements specification (StRS)

The tables below are generated. Each row is an `SRS_Requirement` in this project's Seldon graph, authored once with
`seldon req add --document docs/se/strs.md` and changed only with `seldon req update` (seldon AD-013-R1 to R6); `seldon docs
generate requirements` renders the blocks between the `seldon:projection` markers, and an edit inside them is refused at the
next render. The prose outside the markers is authored. Written by `seldon project new` (SEL-057), which authors no
requirement: they are the operator's needs.

<!-- seldon:projection view="counts" -->
2 requirements: 2 proposed; 2 with no verifying test
<!-- /seldon:projection -->

<!-- seldon:projection view="table" -->
| ID | Need | Source | Status |
|---|---|---|---|
<!-- /seldon:projection -->

## Stakeholder needs

<!-- seldon:projection view="table" section="Stakeholder needs" -->
| ID | Need | Source | Status |
|---|---|---|---|
| AP-StRS-001 | The operator needs the public comment on AACPS draft Policy DM to ask for a definition of AI and a scope statement for embedded features consistent with the Maryland AI Ready Schools Act. | aacps-ai-policy:docs/design/2026-10-31_DN-002_prior_analysis_anchors.md#L38 (DN-002 Comment shape (a), from the operator's earlier review thread, October 2026); factory U-080927b6 (filing 1625fd48) | proposed: disposition: undecided; reason: Comment drafting was Desktop's, under the operator's name (AP-02 RESULT section 8). This repository's comment/ holds only its .gitkeep, and nothing here records whether a comment was submitted before the 2026-11-21 close or what it asked (AP-10).; disposition: undecided |
| AP-StRS-002 | The operator needs the public comment on AACPS draft Policy DM to ask that DM not be adopted until DM-RA is published for comment with it, or else be adopted with a mandatory 12-month review. | aacps-ai-policy:docs/design/2026-10-31_DN-002_prior_analysis_anchors.md#L39-L40 (DN-002 Comment shape (c), from the operator's earlier review thread, October 2026); factory U-70aaf486 (filing 1625fd48) | proposed: disposition: undecided; reason: Comment drafting was Desktop's, under the operator's name (AP-02 RESULT section 8). This repository's comment/ holds only its .gitkeep, and nothing here records whether a comment was submitted before the 2026-11-21 close or what it asked (AP-10).; disposition: undecided |
<!-- /seldon:projection -->
