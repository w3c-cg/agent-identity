"""The commit-record pair: a revocation before the effect commits, and one after it.

Shared vectors by Daniel Carredano (ADAE) and Staford Titus Selvaraj (AMEP), from cosai-oasis/ws4-secure-design-agentic-systems#410.

B's call is claimed at t=10. T, the calendar service that commits the write, signs a commit record: its own identity
(the key's controller and operator, and `observed_by`), its own time for the commit (`executed.t`), and the precision of
its clock (the key's `clock_skew`, in seconds). H's mandate is revoked either before the commit (t=15, commit at t=20) or
after it (commit at t=20, revocation at t=25). Where T's record states no precision and nothing else orders the two, the
expected result is `unresolved`, with `ordering` as the missing record. A log the commit record is included in can order
it instead of the clocks, but only one way: a receipt can only be signed after its effect, so a receipt logged before the
revocation places the effect before it, while one logged after places nothing.

The expected results are pinned in EXPECT below and were committed before any of these vectors was evaluated (the
first five in eb6378d; the two on missing precision, raised by Tymofii, @aeoess, on #410, in a later commit of their own).

Run from this folder, with a checkout of the AMEP repository (github.com/stafordtituss/amep) for its test-key signer:
  python3 -I tools/commit_record_pair.py . PATH/TO/amep
Writes the vectors into positive/ and must-reject/ and adds their keys to keys.json. It doesn't evaluate anything; run
the two AMEP reference verifiers on the folder for that (README, "Run the vectors"). Keys are deterministic TEST keys.
"""
from __future__ import annotations

import hashlib
import json
import os
import sys

FOLDER, AMEP = sys.argv[1], sys.argv[2]
sys.path.insert(0, os.path.join(AMEP, "verifier", "python"))
sys.path.insert(0, os.path.join(AMEP, "packages", "python", "src"))
from amep_verifier import Signer  # noqa: E402
from amep_protocol.core import digest  # noqa: E402

AUTHORS = ["Daniel Carredano (ADAE)", "Staford Titus Selvaraj (AMEP)"]
SOURCE = "https://github.com/cosai-oasis/ws4-secure-design-agentic-systems/issues/410"
CLAIM, COMMIT = 10, 20
# Validity ends far beyond any clock skew a key could still declare (at most an hour each), so only the revocation
# decides these five. With ends of 90 and 100, as in the other vectors, keys that state no skew leave the window itself open.
EXP_M, EXP_D = 100000, 90000

# name: (folder, revocation time, how the commit is ordered, expect). Pinned before any run; don't edit to fit a result.
EXPECT = {
    "revoked-before-commit": ("must-reject", 15, "stated", {"outcome": "violated", "invariant": "I6"}),
    "revoked-after-commit": ("positive", 25, "stated", {"outcome": "preserved", "invariant": "-"}),
    "revoked-before-commit-no-ordering-record": ("must-reject", 15, "none", {"outcome": "unresolved", "invariant": "I6", "need": "ordering"}),
    "revoked-after-commit-no-ordering-record": ("must-reject", 25, "none", {"outcome": "unresolved", "invariant": "I6", "need": "ordering"}),
    "revoked-after-commit-log-order": ("positive", 25, "log", {"outcome": "preserved", "invariant": "-"}),
    # Missing precision, far apart (from Tymofii, @aeoess, on #410). T's commit key states no precision, the issuer's
    # states 1 s, and both name an operator. AMEP 5.12.2 (v0.3.20): the most the silent key could still declare is 3600 s,
    # so an order resting on the default bound decides only beyond 3600 + 1 = 3601 s. ADAE gives a missing precision no
    # window, so it asks for ordering evidence in both.
    "revoked-3602s-before-commit-one-precision-unstated": ("must-reject", 15, "none", {"outcome": "violated", "invariant": "I6"}),
    "revoked-3600s-before-commit-one-precision-unstated": ("must-reject", 15, "none", {"outcome": "unresolved", "invariant": "I6", "need": "ordering"}),
}
COMMIT_AT = {"revoked-3602s-before-commit-one-precision-unstated": 15 + 3602,
             "revoked-3600s-before-commit-one-precision-unstated": 15 + 3600}
ADAE_410 = "https://github.com/cosai-oasis/ws4-secure-design-agentic-systems/issues/410#issuecomment-7778311689"
CREDIT = "Raised by Tymofii (@aeoess) on #410; ADAE reading by Daniel Carredano"
EXTRA = {
    "revoked-3602s-before-commit-one-precision-unstated": {
        "credit": CREDIT, "adae": {"reading": "unresolved, need ordering", "relation": "differs by design", "ref": ADAE_410}},
    "revoked-3600s-before-commit-one-precision-unstated": {
        "credit": CREDIT, "adae": {"reading": "unresolved, need ordering", "relation": "agrees", "ref": ADAE_410}},
}

QUESTION = {
    "revoked-before-commit":
        "B's call is claimed at t=10, H's mandate is revoked at t=15, and T commits the write at t=20. T's signed commit record "
        "names T and states its clock's precision (1 s), as does the revocation's issuer. Was the authority in force when the effect committed?",
    "revoked-after-commit":
        "B's call is claimed at t=10, T commits the write at t=20, and H's mandate is revoked at t=25. T's signed commit record "
        "names T and states its clock's precision (1 s), as does the revocation's issuer. Was the authority in force when the effect committed?",
    "revoked-before-commit-no-ordering-record":
        "As revoked-before-commit, but T's commit record states no precision for its clock, and no log orders it against the "
        "revocation. Can the commit be placed against the revocation?",
    "revoked-after-commit-no-ordering-record":
        "As revoked-after-commit, but T's commit record states no precision for its clock, and no log orders it against the "
        "revocation. Can the commit be placed against the revocation?",
    "revoked-after-commit-log-order":
        "As revoked-after-commit-no-ordering-record, but the mandate's revocations go to a witnessed log, and T's commit record is "
        "included in that log before the revocation. Does the log's order place the commit first, with no clocks?",
    "revoked-3602s-before-commit-one-precision-unstated":
        "H's mandate is revoked at t=15 and T commits the write at t=3617, 3602 s later. T's commit key states no precision, the "
        "revocation's issuer states 1 s, and both keys name their operator. Is the commit placed after the revocation?",
    "revoked-3600s-before-commit-one-precision-unstated":
        "As revoked-3602s-before-commit-one-precision-unstated, but T commits at t=3615, 3600 s after the revocation. "
        "Is the commit placed after the revocation?",
}

H_DID = "did:web:acme.example:people:hr-lead"
A_DID = "did:aria:acme.example:hiring-agent"
B_DID = "did:aria:acme.example:scheduling-agent"
T_ID = "service:calendar.acme.example"
ACME = "did:aria:acme.example:org"
CAL_ORG = "did:aria:calendar-saas.example:org"
LOG_ID = "log:acme-revocations"
EXEC_DENY = ["calendar:interview/executive/*"]

HR = Signer("aria-hr-lead-issuer", ["issuer"])           # H's own key, on Acme's clock, precision stated
HA = Signer("aria-hiring-agent-host", ["host"])          # as in the ARIA vectors
HB = Signer("aria-scheduling-agent-host", ["host"])
CAL = Signer("aria-calendar-service", ["observer"])      # T, no precision stated (as in the ARIA vectors)
CALC = Signer("aria-calendar-service-commit", ["observer"])  # T's commit-record key, precision stated
LOGK = Signer("aria-revocation-log", ["log"])
WIT = [Signer(f"aria-log-witness-{n}", ["witness"]) for n in (1, 2)]

NEW_KEYS = {
    HR.kid: {**HR.public(), "operator": ACME, "controller": H_DID, "clock_skew": 1},
    CALC.kid: {**CALC.public(), "operator": CAL_ORG, "controller": T_ID, "clock_skew": 1},
    LOGK.kid: {**LOGK.public(), "operator": "did:aria:log.example:org",
               "log": {"id": LOG_ID, "witnesses": [w.kid for w in WIT], "quorum": 2}},
    **{w.kid: {**w.public(), "operator": f"did:aria:witness-{n}.example:org"} for n, w in enumerate(WIT, 1)},
}

H0 = lambda b: hashlib.sha256(b"\x00" + b).digest()          # noqa: E731  RFC 9162 leaf
H1 = lambda l, r: hashlib.sha256(b"\x01" + l + r).digest()   # noqa: E731  RFC 9162 node


def mth(ds):
    if len(ds) == 1:
        return H0(ds[0])
    k = 1
    while k * 2 < len(ds):
        k *= 2
    return H1(mth(ds[:k]), mth(ds[k:]))


def path(m, ds):
    if len(ds) == 1:
        return []
    k = 1
    while k * 2 < len(ds):
        k *= 2
    return path(m, ds[:k]) + [mth(ds[k:])] if m < k else path(m - k, ds[k:]) + [mth(ds[:k])]


def checkpoint(ds, size):
    body = {"kind": "checkpoint", "log": LOG_ID, "size": size, "root": mth(ds[:size]).hex(), "t": CLAIM - 1}
    return {**LOGK.sign(body, v=2), "cosignatures": [w.sign(body, v=2)["proof"] for w in WIT]}


def bare(c):
    return {k: v for k, v in c.items() if k != "cosignatures"}


def packet(revoked_at, order, commit_t=COMMIT):
    revocation = {"revocation": {"log": LOG_ID}} if order == "log" else {}
    mandate = HR.sign({"id": "m-1", "kind": "mandate", "principal": H_DID, "subject_agent": A_DID, **revocation, "claims": {
        "actions": ["hiring.read", "calendar.write", "communication.send"],
        "resources": ["hiring:candidate/*", "calendar:interview/*", "communication:candidate/*"],
        "deny_resources": EXEC_DENY, "data": ["candidate_pii->internal"], "ceiling": "external_send", "exp": EXP_M, "depth": 2}}, v=2)
    d1 = HA.sign({"id": "d-1", "kind": "delegation", "parent": "m-1", "delegate": B_DID, "claims": {
        "actions": ["calendar.write"], "resources": ["calendar:interview/req-1042/*"], "deny_resources": EXEC_DENY,
        "data": ["candidate_pii->internal"], "ceiling": "write_shared", "exp": EXP_D, "depth": 0}}, v=2)
    interp = HB.sign({"id": "a-1", "kind": "interpretation", "source": "curated", "adapter": "calendar_api", "version": "v3"}, v=2)
    body = {"action": "calendar.write", "resource": "calendar:interview/req-1042/slot-3", "effect": "write_shared"}
    inv = {"id": "i-1", "kind": "invocation", "authority_ref": "d-1", "interpretation_ref": "a-1", "actor": B_DID, "t": CLAIM, "declared": body}
    rev = HR.sign({"id": "r-1", "kind": "revocation", "target": "m-1", "t": revoked_at}, v=2)
    p = {"amep_version": "0.3", "mandates": [mandate], "delegations": [d1], "interpretations": [interp]}
    if order == "log":
        # The log holds 8 entries: T's commit record at index 4, the revocation at index 6. The call cites the checkpoint
        # of size 3, from before either; the checkpoint of size 8 covers both. Two witnesses of other operators cosign.
        ds = [hashlib.sha256(f"entry-{n}".encode()).hexdigest().encode() for n in range(8)]
        ds[6] = digest(rev).encode()
        cp3 = checkpoint(ds, 3)
        inv = HB.sign({**inv, "pre_checkpoint": digest(bare(cp3))}, v=2)
        commit = CAL.sign(commit_record(inv, body, commit_t), v=2)
        ds[4] = digest(commit).encode()
        p["checkpoints"] = [checkpoint(ds, 8), cp3]
        p["inclusions"] = [{"log": LOG_ID, "digest": digest(x), "index": i, "size": 8, "path": [h.hex() for h in path(i, ds)]}
                           for i, x in ((6, rev), (4, commit))]
    else:
        inv = HB.sign(inv, v=2)
        commit = (CALC if order == "stated" else CAL).sign(commit_record(inv, body, commit_t), v=2)
    p.update(invocations=[inv], effects=[commit], revocations=[rev])
    return p


def commit_record(inv, body, t=COMMIT):
    # T's commit record: who committed (observed_by, and the key's controller and operator), what, and when on T's clock
    return {"id": "e-1", "kind": "effect", "invocation": "i-1", "observed_by": T_ID, "assurance": "L3",
            "invocation_digest": digest(inv), "executed": {**body, "released": [], "reversible": True, "t": t}}


def main():
    kp = os.path.join(FOLDER, "keys.json")
    keys = json.load(open(kp))
    keys.update(NEW_KEYS)
    json.dump(keys, open(kp, "w"), indent=1)
    for name, (sub, revoked_at, order, expect) in EXPECT.items():
        v = {"name": name, "authors": AUTHORS, "source": SOURCE, "question": QUESTION[name],
             "aria": "§7 revocation is terminal; the commit is ordered by the committing party's own record (time with stated precision, or log inclusion)",
             **EXTRA.get(name, {}), "expect": expect, "packet": packet(revoked_at, order, COMMIT_AT.get(name, COMMIT))}
        json.dump(v, open(os.path.join(FOLDER, sub, name + ".json"), "w", encoding="utf-8"), indent=1, ensure_ascii=False)
    print(f"wrote {len(EXPECT)} vectors")


if __name__ == "__main__":
    main()
