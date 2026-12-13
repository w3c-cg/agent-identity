# C1 — A digest binds an object; it does not report that the object was validated

**Exercises.** Reading "the result carries a SHA-256 of the declaration" as "the declaration was
verified".

**Relies on.** §9.5 of `draft-elekula-rats-ai-model-admission-00`: the authorization digest is
SHA-256 over the AAS token bytes. It identifies the object. It asserts nothing about whether that
object was validated.

**Expected.** A result whose appraisal status is "not assessed", carrying a digest that is present and
of the correct length, must not be treated as "passed" merely because the digest is there.

**What a result can show.** Whether the implementation's decision function depends on the digest being
present, as opposed to depending on the appraisal status.

**What a result cannot show.** Whether the implementer understood the intent of §9.5. Only whether the
code path does.
