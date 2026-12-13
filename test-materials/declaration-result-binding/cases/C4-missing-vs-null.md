# C4 — Fidelity: "absent" versus "explicitly null"

**Exercises.** Collapsing "the field was not provided" and "the field was provided as null" into one
case.

**Relies on.** The draft's fields do not all carry the same mandatory status; treating null as "not
provided" hides the reason for a refusal.

**Expected.** A missing mandatory field is refused with a stated reason. An optional field carrying
null is handled by the default, and the reason says so.

**What a result can show.** Whether the implementation distinguishes the two inputs at all.

**What a result cannot show.** Whether its error codes are stable, or which section it would cite.
