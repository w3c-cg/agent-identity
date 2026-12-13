# C2 — Field length and "malformed" are two different judgements

**Exercises.** Conflating a wrong-sized field with an invalid object.

**Relies on.** Appendix B of the same draft types label 7 as `digest32`; §9.3 makes the field
mandatory without making it a statement that appraisal happened.

**Expected.** A 16-octet digest is invalid. A 32-octet digest on a "not assessed" result is valid but
is still not an affirmative outcome.

**What a result can show.** Whether the implementation treats length as a validity rule and keeps it
separate from the outcome.

**What a result cannot show.** Whether its definition of "malformed" matches the draft's: an
implementation may report "rejected" where the draft would say "invalid", and both can be internally
consistent.
