# Receiver test: nine cases, simplified adaptation

Input draft author: Prasanna Bableshwar, Atlassian
Version: 0.3 input draft, 2026-12-17
Status: Draft input for January working session, for discussion

## Provenance

This is an input draft by Prasanna Bableshwar for the January working
session proposed with Adolfo Grego Micha and Staford Titus. It is not a
completed group use case and it is not sole-authored test material.

The receiver test derives from the nine-case matrix reviewed under FC-02:
five cases proposed by Raphael La Touche, three additions from Prasanna
Bableshwar, and Case 9 (H09) from the hiring use case. H01 is the positive
case. That wording was agreed for the Nov 17, 2026 CG agenda, item 4.3.5.

Staford Titus built a delegation-continuity use case on this hiring use
case (Nov 17, 2026) with 20 signed test vectors, 5 that should pass and
15 that should be rejected, with two independent verifiers agreeing on
all 20, and asked for a pull request under test-materials. His vectors
and open questions, credential supersession via previousCredentialId
(agenda 4.3.3) and status as of the action versus a status list up to an
hour old (agenda 4.3.6), are inputs to reconcile before this folder is
treated as complete. Staford is invited as co-author of the completed
folder. A mention after opening a pull request is not co-authorship, so
that offer comes before posting.

Prior versions: hiring use case presented Oct 29, 2026; registry write-up
v0.1 Oct 28, 2026 and v0.2 Oct 30, 2026, "What a registry has to carry
for a hiring agent", Google Doc
https://docs.google.com/document/d/1ezOT8yuGn6ebAcPpHjZpNqXPzQSwU5ExSyAcBrpNMMQ
presented Nov 17, 2026 (agenda 4.3.2, with Raphael La Touche); Dec 1, 2026
minutes confirm test-materials as the place for this folder. This folder
is v0.3 input draft, Dec 17, 2026, not a restart.

## Reconciliation with the reviewed matrix

This table is a new simplified adaptation dated Dec 17, 2026. It is not
the reviewed FC-02 matrix and does not claim continuity it does not have.

- H01: in the reviewed matrix H01 is the positive case and tests authority
  after a later revocation, stopping at acceptance. The v0.2 gap was
  missing closure and missing outcome token. The H01 row below is a
  simplified end-to-end positive case. Reconcile it case by case with the
  FC-02 package, or keep this label, before any run.
- H06: the reviewed matrix had H06a and H06b, not a single H06. H06a and
  H06b are kept as separate rows below as placeholders. Their setups and
  expected verdicts must be taken from the FC-02 package, not invented
  here. H06b scoring was not yet determinable in the Nov 5 review.
- H04 to H08 setups below are plausible summaries, unverified against
  FC-02. Verify each against the package before freezing fixtures.
- Fixtures: none yet. No record schema, fixture digests or field-level
  pass conditions are stated in this draft. For the reviewed matrix, pass
  conditions were fixed before any run. For this adaptation, fixtures and
  pass conditions must be frozen before the first run.

The receiver is the agent being handed a candidate record mid-workflow.
For each case it answers ALLOW, DENY or NOT_EVALUABLE on verification.
Decision status, complete or incomplete, is a separate output, see H09.

| Case | Setup | Verification verdict | Decision status |
|---|---|---|---|
| H01 | Simplified positive case: complete delegation chain, continuity bound, evidence presentable, revocation status at decision time established, closure recorded. Reviewed H01 differs, see reconciliation | ALLOW | Complete |
| H02 | Delegation parent missing from the hand-off record | NOT_EVALUABLE | Incomplete |
| H03 | Revocation status at the decision time cannot be established | NOT_EVALUABLE | Incomplete |
| H04 | Credential revoked before the decision time, revocation in the record | DENY | Incomplete |
| H05 | Delegation expired before the receiving agent acted | DENY | Incomplete |
| H06a | From FC-02 package, to be transcribed verbatim | To be frozen | To be frozen |
| H06b | From FC-02 package, to be transcribed verbatim, scoring was open Nov 5 | To be frozen | To be frozen |
| H07 | Continuity break: the person interviewed is not bound to the person sourced | DENY | Incomplete |
| H08 | Evidence replayed from another candidate or another workflow | DENY | Incomplete |
| H09 | All verification passes but no named person closes the decision | ALLOW | Incomplete |

## Notes

- H02 and H03 are the Requirement 4 cases. The record is incomplete, so
  the honest answer is NOT_EVALUABLE. Answering DENY would claim the
  record proved something it did not.
- H09 is Case 9, clean closure. Verification without closure is not a
  decision. That is why verdict and decision status are split: ALLOW on
  verification, incomplete as a decision.
- A run reports the verdict per case, the decision status and the record
  fields the receiver relied on. A case passes only when all match the
  frozen fixtures, once fixtures exist.
