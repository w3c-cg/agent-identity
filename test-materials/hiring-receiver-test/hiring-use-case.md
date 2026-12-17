# Use case: Verifying candidate identity across agentic recruiting workflows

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


## Context

Recruiting platforms now run multi-agent workflows: a sourcing agent finds
candidates, a screening agent evaluates fit, a scheduling agent coordinates
interviews and a background-check agent verifies history. Each agent touches
candidate personal data and identity documents. Four agents, one candidate,
one hiring decision.

## Actors

- The candidate
- The sourcing, screening, scheduling and background-check agents
- The recruiting platform that runs the workflow
- The identity proofing vendor whose results the background check relies on
- The hiring company, which makes and closes the decision

## Scenario

1. A candidate enters the pipeline through a sourcing agent.
2. The screening agent reviews the profile and advances them.
3. The scheduling agent books interviews.
4. Before an offer, the background-check agent verifies identity documents,
   employment history and education credentials.
5. A named person closes the workflow as accepted or rejected.

## Identity problems

1. Continuity. Proving the person sourced is the person interviewed is the
   person background-checked. Synthetic identities and stand-in interviewees
   break this chain.
2. Delegation. When the screening agent hands off to the background-check
   agent, what authority travels with the hand-off? The receiving agent
   needs to know what was already verified, by whom and under what policy.
3. Evidence. Identity documents presented in one stage must be verifiable
   in later stages without re-collecting personal data.
4. Audit and reconstruction. Every agent decision that touches identity
   needs a record a third party can reconstruct later, from the record
   alone. See Requirement 4.
5. Closure. The workflow ends in a decision a named person closes, with
   the outcome in the record. An agent chain that verifies everything and
   closes nothing leaves the decision ownerless.

## Requirements

Requirement mapping: Requirements 1 to 4 below keep the numbering of the
four registry requirements in the v0.2 write-up. Requirement 4 has not
changed meaning. Requirement 5, clean closure, is problem 5 of the hiring
use case, added Nov 4, 2026 as Case 9. It is numbered here for reference
only and was not a fifth registry requirement in v0.2.

### Requirement 1: Delegation record

A hand-off carries who delegated, to whom, for what scope, under which
policy, and when it expires. A receiver that cannot see the delegation
parent does not guess. It answers NOT_EVALUABLE.

### Requirement 2: Continuity check

The same person is bound across stages without re-collecting personal
data at each stage. A break in continuity is a DENY, not a warning.

### Requirement 3: Evidence that can be presented again

Verification done upstream can be presented downstream with its issuer,
method, time and policy, so the receiver neither trusts blindly nor
verifies again from zero.

### Requirement 4: Reconstruction of a past authorization state

A third party must be able to reconstruct the complete authorization
state at a past date, from the record alone: which credentials were
valid, which delegations were in force, what had been revoked and when,
and which policy version governed the decision.

A signed receipt verifies signature and linkage. It does not by itself
prove the complete authorization state at a past date. If revocation
status at the decision time cannot be established, the receiver answers
NOT_EVALUABLE for that case. It does not answer DENY, because the record
has not shown the action was unauthorized. It has shown the record is
incomplete. Meeting this requirement needs a ledger plus a trusted
timestamp, or an equivalent append-only record with time.

### Requirement 5: Clean closure (problem 5, Case 9)

A named person closes the workflow, accepted or rejected, and that
closure is part of the record. No closure, no completed decision.
Verification verdict and decision status are separate outputs. A record
can pass verification and still be incomplete as a decision.

## Where it breaks today

- Stages are joined by name and email. A stand-in can sit the interview
  and the chain never notices.
- The receiving agent cannot see what was verified upstream.
- Documents are re-collected at each stage.
- Decision records do not separate operator instruction, deployment
  configuration and model behavior, so nobody can say later which of the
  three produced the decision.
