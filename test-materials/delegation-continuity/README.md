# Delegation continuity: test materials

| | |
|---|---|
| **Title** | Delegation continuity across agent hops |
| **Authors** | Staford Titus Selvaraj (independent) and Matthew Fuchs |
| **Date / version** | 2026-12-06 / 0.4 |
| **Status** | Draft, for discussion at the 15 December 2026 meeting |
| **Licence** | Apache 2.0 (vectors and code), as in the source repository |

## What it tests

When a human authorizes an agent, and that agent delegates part of the work to a second agent, can a receiver or an auditor show that what the second agent did stayed within what the human authorized?

```
H  did:web:acme.example:people:hr-lead        authorizes
A  did:aria:acme.example:hiring-agent         delegates a narrower scope to
B  did:aria:acme.example:scheduling-agent     which calls
T  service:calendar.acme.example              and T signs what it actually did
```

The scenario extends the group's hiring use case by one delegation hop. Each vector is a signed evidence packet and an expected outcome: `preserved`, `violated` or `unresolved` (the evidence can't show it either way).

## What is here now

23 vectors, 6 in `positive/` and 17 in `must-reject/`. Twenty cover the five questions raised on this list in September:

| Question | Vectors |
|---|---|
| Can B prove whose authority it is exercising? | `within-bounds`, `identity-only`, `self-issued-delegation` |
| Which constraints from H's authorization survived? | `delegation-drops-a-deny`, `deny-added-by-delegate`, `delegation-outlives-parent` |
| Did A have authority to re-delegate? | `redelegation-without-right`, `depth-not-decreasing` |
| Did the effective scope expand along the chain? | `delegation-widens-scope`, `delegation-raises-effect-class`, `effect-outside-delegated-scope`, `executed-differs-from-declared` |
| Has any upstream authorization been revoked? | `root-revoked-before-action`, `status-shows-revoked`, `stale-status`, `fresh-status`, `revoked-after-the-action` |

Three further vectors cover required human approval: `approval-bound-to-effect`, `approval-for-a-different-effect` and `approval-replayed`. [`USE-CASE.md`](USE-CASE.md) maps them to ARIA and lists the open questions.

**With ARIA identities** (proposed at the 1 December meeting). In these three, each key names its operator by the ARIA principal DID of the organisation that runs it (`did:aria:acme.example:org`), and its controller by the agent's or service's own DID. So whether a record is independent, and who may delegate, are decided by ARIA identities rather than key names.

| Vector | What happens | Expected |
|---|---|---|
| `aria-receipt-from-another-principal` | The candidate's mail provider, a different ARIA principal from Acme, signs that A's invitation was sent | `preserved` |
| `aria-receipt-from-the-agents-own-principal` | The only record is from Acme's own mail relay, the agent's own principal | `unresolved` (I10): not independent |
| `aria-hand-off-widens-scope` | B, holding a delegation for requisition 1042, hands reminders on to C for every interview | `violated` (I1), blamed on the delegator |

## Planned for 15 December

Matthew Fuchs's formal model of this use case (Lean, `mattdfuchs/agent-action-model`) contributes the following, in [`from-the-model/`](from-the-model/), which describes the format and lists each planned file:

- **the correct run, and the refused substitutions** the model rules out;
- **revoking `d-1`, the middle hop.** Every current revocation vector targets the mandate. This case is from Kenne Ives's review on this list;
- **a `d-1` signed by the root principal, with the agent as proposer**, the shape in Matthew's scenario.

And, closing Kenne's open question 1 (a delegation signed by its own delegate):

- **who may sign a delegation.** A delegation's signer must hold its parent (the parent's `subject_agent` or `delegate`), or be the root mandate's principal. This is the model's extension X15, adopted in AMEP suite v0.3.15. AMEP decides a delegation signed by anyone else as `violated` (I1), blamed on the delegator, because the evidence is complete and shows the wrong party signed. Whether the group agrees with that outcome, or prefers `unresolved`, is a question for the meeting.

## Run the vectors

The evidence format is AMEP (Agentic Mandate Evidence Protocol), an open specification with an IETF individual Internet-Draft ([draft-stafordtituss-agentic-mandate-evidence](https://datatracker.ietf.org/doc/draft-stafordtituss-agentic-mandate-evidence/)). It has two reference verifiers by the same author: `amep-protocol` on PyPI and `@stafordtituss/amep` on npm. From this folder:

```
npx --package @stafordtituss/amep@0.3.7 amep-protocol check-suite .
```

Or, with no install and no network, open [`verify.html`](verify.html) in a current browser and click "Run all vectors". Both verifiers agree with the expected outcome on all 23 vectors (checked with release 0.3.7 of both).

[`expected-results.json`](expected-results.json) lists every vector's expected outcome and deciding invariant in one file, generated from the vectors themselves by `python3 tools/expected_results.py .`. Regenerate it after adding a vector.

## Relation to ARIA

ARIA identifies agents and their principals. These materials test the authority that passes **between** those identities. ARIA §6 plans this but doesn't yet specify it in detail. ARIA AP 1.0 refuses delegated credentials, so nothing here is an ARIA conformance test today. The materials are offered as input for when sub-agent credentials are specified.

## Keys and data

`keys.json` holds **public** test keys only, derived deterministically from public labels. They protect nothing and must not be reused. The folder contains no personal data: every identifier is fictitious.
