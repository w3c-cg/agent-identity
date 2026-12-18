# Hiring receiver test

- Title: Verifying candidate identity across agentic recruiting workflows
- Input draft author: Prasanna Bableshwar, Atlassian
- Date: 2026-12-17
- Version: 0.3 input draft
- Status: Draft input for January working session, for discussion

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

## What this tests

Whether a receiving agent in a multi-agent hiring workflow can decide, from
the record handed to it, whether it may rely on identity verification done
by an earlier agent. The receiver answers one of three ways: ALLOW, DENY or
NOT_EVALUABLE. NOT_EVALUABLE is not a soft DENY. It means the record does
not let the receiver establish a fact the decision depends on.

For the reviewed FC-02 matrix, pass conditions were fixed before any run.
This Dec 17 table is a simplified adaptation, see `receiver-test.md`. It
has no fixtures, record schema or field-level pass conditions yet. Draft
cases with expected verdicts are stated here. Fixtures and pass conditions
must be frozen before the first run of this adaptation, so an
implementation is not graded against conditions written after seeing its
output.

## Relation to ARIA

This is an input document for the group. It is not a deliverable of the
group and it does not imply endorsement by the group or by ARIA.

The hiring workflow is a concrete case for the questions a registry has to
answer: who answers for each agent, what authority travelled with a
hand-off, and whether a third party can reconstruct the authorization state
at a past date. Requirement 4 in `hiring-use-case.md` states that last
question in full. A signed receipt verifies signature and linkage. It does
not by itself prove the complete authorization state at a past date. That
needs a ledger plus a trusted timestamp, or an equivalent record.

## Files

- `hiring-use-case.md`: the use case, actors, problems and requirements.
- `receiver-test.md`: simplified adaptation of the nine-case receiver
  test, H01 to H09, with reconciliation notes.
