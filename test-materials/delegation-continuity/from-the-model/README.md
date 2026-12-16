# Cases from the formal model

This folder holds the cases contributed from Matthew Fuchs's formal model of this use case (Lean, [`mattdfuchs/agent-action-model`](https://github.com/mattdfuchs/agent-action-model)). Each one comes with the model's own reading of it, so the group can compare the model's answer with the expected outcome.

## Here now

| File | Case | Expected outcome | Source |
|---|---|---|---|
| `middle-hop-revoked.json` | `d-1`, the middle hop of H to A to B to C, revoked after C's call is claimed (t=10) and before T commits it (t=20); the mandate stays in force; T signs the commit record | `violated` (I6) at the effect, blamed on the agent | Kenne Ives's review; AMEP Section 5.12.9 |
| `middle-hop-revoked-acceptance-only.json` | The same, with only T's acceptance (a 202) and no commit record | `unresolved` (I7), need `receipt` | as above |

Their `model` member names no Lean statement yet (`statement` is `null`). It is to be added from the model, at a pinned commit.

## Planned for 15 December

| File | Case | Expected outcome | Source |
|---|---|---|---|
| `correct-run.json` | The model's correct run, end to end | `preserved` | the model |
| `substitution-*.json` | Each substitution the model refuses: one file per substitution | `violated` or `unresolved`, as the model and AMEP agree | the model |
| `d1-signed-by-root-principal.json` | `d-1` signed by H, the root principal, with A as proposer | `preserved` | the model's scenario |

## Format

The same as `positive/` and `must-reject/`: one JSON file per case, with

- `name`: a short phrase;
- `question`: which of the five questions it answers (see the folder README);
- `aria`: the ARIA section it relates to, or `null`;
- `model`: *(this folder only)* the model's statement of the case: the Lean definition or theorem it comes from, at a pinned commit of `mattdfuchs/agent-action-model`;
- `expect`: `{"outcome": ..., "invariant": ...}`;
- `packet`: the signed AMEP 0.3 evidence packet, using the keys in `../keys.json`. New parties get new keys there, derived the same way.

## Adding a case

1. Put the file here.
2. Regenerate the expected-results file from the folder root: `python3 tools/expected_results.py .`
3. Check both verifiers agree with it: `npx --package @stafordtituss/amep@0.3.6 amep-protocol check-suite from-the-model`, and the Python verifier with `pip install amep-protocol==0.3.6`, then `amep-protocol check-suite from-the-model`.

A case where the model and AMEP disagree is worth keeping: give it the outcome the authors agree is right, and say in `model` where the two differ. That disagreement is what the meeting should discuss.
