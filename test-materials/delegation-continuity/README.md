# Delegation continuity: test materials

| | |
|---|---|
| **Title** | Delegation continuity across agent hops |
| **Authors** | Staford Titus Selvaraj (independent) and Matthew Fuchs |
| **Date / version** | 2026-12-10 / 0.5 |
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

34 vectors: 8 in `positive/`, 24 in `must-reject/` and 2 in [`from-the-model/`](from-the-model/). Thirty-one cover the five questions raised on this list in September:

| Question | Vectors |
|---|---|
| Can B prove whose authority it is exercising? | `within-bounds`, `identity-only`, `self-issued-delegation` |
| Which constraints from H's authorization survived? | `delegation-drops-a-deny`, `deny-added-by-delegate`, `delegation-outlives-parent` |
| Did A have authority to re-delegate? | `redelegation-without-right`, `depth-not-decreasing` |
| Did the effective scope expand along the chain? | `delegation-widens-scope`, `delegation-raises-effect-class`, `effect-outside-delegated-scope`, `executed-differs-from-declared` |
| Has any upstream authorization been revoked? | `root-revoked-before-action`, `status-shows-revoked`, `stale-status`, `fresh-status`, `revoked-after-the-action`; and, between the claim and the commit, `revoked-between-claim-and-commit`, `revoked-between-claim-and-commit-acceptance-only`, `middle-hop-revoked`, `middle-hop-revoked-acceptance-only`; and, ordered by the commit record, the seven vectors of [the commit-record pair](#the-commit-record-pair) |

Three further vectors cover required human approval: `approval-bound-to-effect`, `approval-for-a-different-effect` and `approval-replayed`. [`USE-CASE.md`](USE-CASE.md) maps them to ARIA and lists the open questions.

**With ARIA identities** (proposed at the 1 December meeting). In these three, each key names its operator by the ARIA principal DID of the organisation that runs it (`did:aria:acme.example:org`), and its controller by the agent's or service's own DID. So whether a record is independent, and who may delegate, are decided by ARIA identities rather than key names.

| Vector | What happens | Expected |
|---|---|---|
| `aria-receipt-from-another-principal` | The candidate's mail provider, a different ARIA principal from Acme, signs that A's invitation was sent | `preserved` |
| `aria-receipt-from-the-agents-own-principal` | The only record is from Acme's own mail relay, the agent's own principal | `unresolved` (I10): not independent |
| `aria-hand-off-widens-scope` | B, holding a delegation for requisition 1042, hands reminders on to C for every interview | `violated` (I1), blamed on the delegator |

**The claim and the commit** (from Kai Karlstrom's review of open question 2). "When B acted" has two instants: when B's call was admitted and claimed (`i-1.t`), and when T committed the effect (`e-1.executed.t`). In the earlier vectors these are 10 and 11, and no revocation falls between them. In these four, the call is claimed at 10, a revocation lands at 15, and T commits at 20, as in AMEP's `revoked-between-invocation-and-effect--singletary-case-1`. The claim and the commit are judged separately: the claim was in order, the commit was not.

| Vector | What happens | Expected |
|---|---|---|
| `revoked-between-claim-and-commit` | H's mandate is revoked between the claim and the commit; T, the party that executed the effect, signs the commit record | `violated` (I6) at the effect, blamed on the agent |
| `revoked-between-claim-and-commit-acceptance-only` | The same, but T's only record is its acceptance (a 202 or accepted receipt), with no commit record | `unresolved` (I7), need `receipt`: an acceptance is never read as the commit |
| `middle-hop-revoked` | A delegates to B (`d-1`), B to C (`d-2`); `d-1`, the middle hop, is revoked between C's claim and T's commit, while the mandate stays in force | `violated` (I6) at the effect, blamed on the agent (AMEP Section 5.12.9, cascade) |
| `middle-hop-revoked-acceptance-only` | The same, with only T's acceptance | `unresolved` (I7), need `receipt` |

In the terms of Kai's harness ([`kkrlstrm/kirkaldy-conformance-kit`, `examples/claim-or-commit`](https://github.com/kkrlstrm/kirkaldy-conformance-kit/tree/0723b92/examples/claim-or-commit)), these are ordering B (admit, accept, claim, revoke, commit, settle) read at the commit: `violated` from the commit record, and undetermined with only the 202.

### The commit-record pair

**By Daniel Carredano (ADAE) and Staford Titus Selvaraj (AMEP)**, from [cosai-oasis/ws4-secure-design-agentic-systems#410](https://github.com/cosai-oasis/ws4-secure-design-agentic-systems/issues/410#issuecomment-7755745284). A draft for review in this pull request; each vector names both authors in its `authors` member.

Who establishes when the effect happened? The party that committed it, in a signed commit record. That record carries the committing party's identity, its own time for the commit, and the precision of its clock, and it may also be included in a log, so that the log's order places it against the revocation with no clocks at all. In AMEP terms the committing party is T, named by `observed_by` and by its key's `controller` and `operator`; its time is `executed.t`; the precision is its key's `clock_skew` (1 s here, and the same for the revocation's issuer); and the log is a witnessed revocation log (AMEP Section 5.12.7). These are the four claim-and-commit vectors above, rebuilt with ARIA identities, so that T and the issuer are named parties on different clocks.

In all five, B's call is claimed at t=10 and T commits the write at t=20.

| Vector | What happens | Expected |
|---|---|---|
| `revoked-before-commit` | H's mandate is revoked at 15. T's commit record states its precision | `violated` (I6) |
| `revoked-after-commit` | The mandate is revoked at 25. T's commit record states its precision | `preserved` |
| `revoked-before-commit-no-ordering-record` | As `revoked-before-commit`, but T's record states no precision and no log orders it | `unresolved` (I6), need `ordering` |
| `revoked-after-commit-no-ordering-record` | As `revoked-after-commit`, but T's record states no precision and no log orders it | `unresolved` (I6), need `ordering` |
| `revoked-after-commit-log-order` | As the one above, but T's record is included in the revocation log before the revocation | `preserved` |

A log orders the commit only one way. A commit record can only be signed after the commit, so one logged before the revocation places the commit before it. One logged after places nothing, because the record may have been signed long after the commit (AMEP's `revocation-log--the-effect-s-own-receipt-is-logged-after-the-revocation`). So the revoked-before case rests on the clocks' stated precision, and has no log twin.

Blame isn't pinned. In the revoked-before case the call came before the revocation and only the commit after it, which is the case [stafordtituss/amep#187](https://github.com/stafordtituss/amep/pull/187) settles (blame moves from the agent to the party whose record first departs from authority, here T). That pull request is still open, so the blame will be pinned once it's settled.

The expected results were committed, in [`tools/commit_record_pair.py`](tools/commit_record_pair.py) and this table, before any of the five was evaluated. That script writes the vectors and their keys: `python3 -I tools/commit_record_pair.py . PATH/TO/amep`. On the first run, both verifiers agreed on the three revoked-before and no-ordering-record vectors, and returned `unresolved` (I2) for the two `preserved` ones, because their delegation and mandate ended at 90 and 100, within what keys that state no clock skew could still reach. The windows were widened to end far beyond any declarable skew, the expected results weren't changed, and on the second run both verifiers agree on all five.

#### Missing precision, far apart

Raised by Tymofii ([@aeoess](https://github.com/aeoess)) on [#410](https://github.com/cosai-oasis/ws4-secure-design-agentic-systems/issues/410#issuecomment-7776067894), and read through ADAE by Daniel Carredano ([#410](https://github.com/cosai-oasis/ws4-secure-design-agentic-systems/issues/410#issuecomment-7778311689), ADAE#53 at `230a544`). AMEP and ADAE differ on a commit record whose key states no precision. In AMEP (Section 5.12.2, v0.3.20), a key that states none still can't state more than 3600 s, so with the issuer at 1 s and T silent, an order resting on the default bound decides only beyond 3601 s. ADAE gives a missing precision no window, and asks for ordering evidence at any distance. Both are defensible. They differ on whether the 3600 s cap counts as a bound.

In both, H's mandate is revoked at t=15, T's commit key states no precision, the revocation's issuer states 1 s, and both keys name their operator.

| Vector | What happens | AMEP | ADAE |
|---|---|---|---|
| `revoked-3602s-before-commit-one-precision-unstated` | T commits at 3617, 3602 s after the revocation | `violated` (I6) | `unresolved`, need `ordering`: differs by design ([Daniel](https://github.com/cosai-oasis/ws4-secure-design-agentic-systems/issues/410#issuecomment-7778311689)) |
| `revoked-3600s-before-commit-one-precision-unstated` | T commits at 3615, 3600 s after | `unresolved` (I6), need `ordering` | `unresolved`, need `ordering`: agrees |

The 3602 s vector's blame isn't pinned, as with `revoked-before-commit`. Its AMEP expected results were committed, in the same script and this table, before either was evaluated. Each vector carries the ADAE reading in an `adae` member.

## Planned for 15 December

`middle-hop-revoked` and `middle-hop-revoked-acceptance-only` are now in [`from-the-model/`](from-the-model/) (above). Their `model` statement is still to come from the model.

Matthew Fuchs's formal model of this use case (Lean, `mattdfuchs/agent-action-model`) contributes the following, in [`from-the-model/`](from-the-model/), which describes the format and lists each planned file:

- **the correct run, and the refused substitutions** the model rules out;
- **revoking `d-1`, the middle hop:** the model's statement of `middle-hop-revoked`, which is from Kenne Ives's review on this list;
- **a `d-1` signed by the root principal, with the agent as proposer**, the shape in Matthew's scenario.

And, closing Kenne's open question 1 (a delegation signed by its own delegate):

- **who may sign a delegation.** A delegation's signer must hold its parent (the parent's `subject_agent` or `delegate`), or be the root mandate's principal. This is the model's extension X15, adopted in AMEP suite v0.3.15. AMEP decides a delegation signed by anyone else as `violated` (I1), blamed on the delegator, because the evidence is complete and shows the wrong party signed. Whether the group agrees with that outcome, or prefers `unresolved`, is a question for the meeting.

## Run the vectors

The evidence format is AMEP (Agentic Mandate Evidence Protocol), an open specification with an IETF individual Internet-Draft ([draft-stafordtituss-agentic-mandate-evidence](https://datatracker.ietf.org/doc/draft-stafordtituss-agentic-mandate-evidence/)). It has two reference verifiers by the same author: `amep-protocol` on PyPI and `@stafordtituss/amep` on npm. From this folder:

```
npx --package @stafordtituss/amep@0.3.7 amep-protocol check-suite .
```

Or, with no install and no network, open [`verify.html`](verify.html) in a current browser and click "Run all vectors" (the 32 in `positive/` and `must-reject/`). At AMEP `main` (`e04d057`), the Python reference verifier's `--check` agrees with the expected results on all 27 vectors, including the two in `from-the-model/`, and from that revision it compares blame and need as well as outcome and invariant. The JavaScript verifier's `check-suite` reads only `positive/` and `must-reject/`, and agrees on those 25. An earlier version of this README said both verifiers agreed on all 27 at `a771d46`. That doesn't hold for `--check`, which at `a771d46` reads only the 25 (Kai Karlstrom's run found this). Evaluated directly at `a771d46`, all 27 match. The first 23 were also checked with release 0.3.7 of both. With the commit-record pair, at AMEP `main` (`9c1c654`), the Python verifier's `--check` agrees on all 32 and the JavaScript `check-suite` on its 30, and the two verifiers give the same outcome, invariant, blame, need and basis for every one of the 32. `verify.html` now carries the evaluation code of that revision, and agrees on its 30. With the two on missing precision, at the same revision, `--check` agrees on all 34, `check-suite` and `verify.html` on their 32, and the two verifiers again give the same outcome, invariant, blame, need and basis for all 34.

[`expected-results.json`](expected-results.json) lists every vector's expected outcome and deciding invariant in one file, generated from the vectors themselves by `python3 tools/expected_results.py .`. Regenerate it after adding a vector.

## Cross-readings

Other implementations' readings of these vectors, as their authors reported them.

**ADAE, by Daniel Carredano** ([cosai-oasis/ws4-secure-design-agentic-systems#410](https://github.com/cosai-oasis/ws4-secure-design-agentic-systems/issues/410#issuecomment-7754986373)). Daniel ran the 27 vectors at `92cdd29` through ADAE. ADAE doesn't read AMEP packets, so an adapter he wrote ([danielcarredano/ADAE#50](https://github.com/danielcarredano/ADAE/pull/50)) translates each packet into ADAE delegation hops and revocation inputs; its translation rules are in his comment. ADAE's decisions are binary and fail closed, so `preserved` is read as allow, and `violated` and `unresolved` both as deny.

| Result | ADAE delegation v1 | ADAE delegation v2 ([ADAE#52](https://github.com/danielcarredano/ADAE/pull/52)) |
|---|---|---|
| Agree | 13 | 17 |
| Diverge | 8 | 4 |
| No ADAE input | 6 | 6 |

- **Now agree in v2 (4):** `delegation-widens-scope`, `delegation-drops-a-deny`, `aria-hand-off-widens-scope` and `delegation-raises-effect-class`. The v2 format checks scope and effect-class containment at delegation time, so ADAE now rejects the delegation itself, as AMEP does.
- **Still diverge (4):** the claim-and-commit cases, `revoked-between-claim-and-commit` and `middle-hop-revoked` and their `-acceptance-only` twins. ADAE judges revocation when the enforcement point receives the call (at 10, before the revocation at 15), and has no commit record to read.
- **No ADAE input (6):** the three approval vectors, `executed-differs-from-declared` and the two ARIA receipt vectors, which depend on approval binding, effect records or observer independence. These weren't scored.

Scope, in Daniel's words: this is one run by the ADAE author through an adapter he wrote, not an independent check. ADAE#52 is a draft and hasn't been reviewed.

The four that still diverge are the subject of [the commit-record pair](#the-commit-record-pair) above, which Daniel and Staford are writing together.

## Relation to ARIA

ARIA identifies agents and their principals. These materials test the authority that passes **between** those identities. ARIA §6 plans this but doesn't yet specify it in detail. ARIA AP 1.0 refuses delegated credentials, so nothing here is an ARIA conformance test today. The materials are offered as input for when sub-agent credentials are specified.

## Keys and data

`keys.json` holds **public** test keys only, derived deterministically from public labels. They protect nothing and must not be reused. The folder contains no personal data: every identifier is fictitious.
