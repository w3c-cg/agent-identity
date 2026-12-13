# C3 — A result names the version of the declaration it judged

**Exercises.** Treating an updated declaration as "the same thing, newer".

**Relies on.** The draft binds results to declarations by digest; a different digest is a different
object, not an update of the same object.

**Expected.** After the declaration changes, an old result must not become a judgement about the new
declaration. Either a new binding exists, or the result is explicitly labelled as being about the
earlier version.

**What a result can show.** Whether the implementation uses the digest as a version identifier.

**What a result cannot show.** Whether it performed any semantic comparison; only whether it noticed
the object changed.
