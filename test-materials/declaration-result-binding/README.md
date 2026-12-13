# Declaration/result binding — four cases the group can run without the author

- **Title**: Declaration/result binding — four cases the group can run without the author
- **Authors and affiliation**: Xinghua Zhao, independent researcher, no organisation represented (ORCID 0009-0001-0512-1237)
- **Date and version**: 2026-12-13, v0.1 (draft for discussion)
- **What it tests**: whether a signed result *about* a declaration can be told apart from the
  declaration itself, and whether a digest that identifies an object is mistakenly read as an
  assertion that the object was validated
- **Whether it relates to ARIA, and how**: see the section below — three of the four cases have a
  direct counterpart in ARIA's published model, one does not
- **Status**: draft, for discussion

## Relation to ARIA

Read from the public description at <https://www.aria.bar> (landing page and the links it gives to
`/spec`, `/protocol`), not from the normative spec text: I have not read `spec` in full, and nothing
below claims conformance.

- **C1 has a direct counterpart.** ARIA separates *is this credential genuine* from *is its status
  acceptable to me*: verification and revocation status are separate steps, and "each carrier
  decides how fresh a status it accepts". That is the same distinction C1 asks an implementation to
  make explicit: an identifier being present is not a statement that the thing was checked.
- **C2 maps partly.** ARIA's composite signature rule ("ML-DSA-65 + Ed25519, both must verify") is a
  length-and-algorithm requirement that must not be read as "signature present therefore valid".
  The draft's `digest32` case is the same shape at the field level.
- **C3 maps to the Trust Ledger.** ARIA enumerates credential states — `active`, `suspended`,
  `revoked`, `expired`, `tombstoned`, `superseded` — and treats lifecycle events as an append-only
  record. `superseded` is precisely the state that C3 asks about: an old result must not silently
  become a judgement about a new declaration.
- **C4 does not map.** I did not find, in the published description, a rule that distinguishes "field
  absent" from "field explicitly null". So C4 should be read as a RATS-text question unless someone
  who has read the spec says ARIA has an equivalent.

## What is deliberately not claimed

- These four cases do not cover declaration semantics broadly; they cover one failure family:
  reading an identifier as a verdict.
- The wording is adapted from `draft-elekula-rats-ai-model-admission-00`, a RATS-context document.
  If this group wants it, the wording needs rewriting in the group's own terms.
- There is no pass mark. A disagreement between an implementation and the "expected" column is a
  result to record, not a failure to fix.

## How to run it without the author

Each case gives three things: what it exercises, the sentence it relies on, and what a result can and
cannot show. Every judgement is yes / no / cannot-determine, so it can be made by hand — no tooling of
mine is needed. AMEP's verifiers can consume the same inputs.

See `cases/` for the four case files.
