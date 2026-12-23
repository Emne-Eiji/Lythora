# Lythora M0.4 — Clean-Room Implementation Governance

**Date:** 2026-12-22 · **Operator:** Saffron (Perch) · Documentation-only.

**Scope note:** this report defines an operational process that keeps inherited implementation material out of the Lythora codebase. It is an engineering governance document. It makes no legal conclusion and does not claim that any process guarantees legal clean-room status; the licensing question was assessed separately (M0.2: unresolved chain; owner chose independent implementation regardless).

---

## 1. The two material classes

Every piece of external material falls into exactly one class, and the class determines what implementation agents may do with it.

### Product-level reference material — usable as input

Permitted inputs to specifications and implementation:

- **Observed behaviour:** running the Glint application and observing what it does (features, UX flow, response to input, error presentation).
- **Feature expectations:** "the home screen shows library folders with thumbnails", "Space toggles play", "resume position survives restart".
- **Public product requirements** written by the Lythora owner.
- **Independently licensed technical documentation:** MDN, WHATWG/W3C specs, Tauri/Vite/Rust docs, FFmpeg docs, axum examples, platform API references.
- **Published format/container specifications** (Matroska, MP4/fMP4, WebVTT, SRT conventions).

### Implementation material — excluded

Not permitted as input to Lythora code, at any stage:

- Glint source code (any language, any commit, any ref).
- Glint test code and fixtures.
- Glint internal algorithms, data structures, module decomposition, naming schemes, or comment text.
- Implementation-specific Glint documentation (architecture notes, changelogs describing internal design).
- Glint assets (icons, artwork, screenshots, marketing).
- Cosmetic transforms of any of the above (renaming, restructuring, "rewriting in different words") — these are derivative works, not independent implementations.

The M0.3 inventory is the authoritative list of which files are implementation material (255 remove-or-replace files).

## 2. How implementation agents work

Rules for every agent or developer touching Lythora code:

1. **Spec-first.** Each work item starts from a written Lythora specification: responsibilities, inputs/outputs, error behaviour, acceptance criteria. The spec cites product requirements and public documentation — never Glint source.
2. **Inspection boundary.** An agent may read: Lythora's own code and specs, the M0.3/M0.4 reports, public documentation, and (as evidence only) the file *list* and *classification* in M0.3. An agent may not open Glint source files while writing Lythora code. Reading the Glint clone for behavioural observation belongs to a separate QA role, whose findings feed specs as behaviour descriptions, not code.
3. **Independent decisions are documented.** Where an implementation choice could plausibly have been "influenced" by having seen Glint's code, the spec records the decision and its independent rationale (e.g. "range requests served via axum's standard header handling, per axum docs" rather than describing Glint's approach).
4. **No borrowing under pressure.** If an agent is stuck and tempted to look at Glint, the correct move is to consult public documentation or escalate — not to peek. Peeking is the failure mode this governance exists to prevent.
5. **Provenance ledger.** Each merged work item appends to `report/PROVENANCE_LEDGER.md` (created at implementation start): work item, files added, spec reference, external documentation consulted (URLs), date. This is the audit trail for "independently implemented".

## 3. Checking the final replacement

Verification that the delivered codebase respects the boundary:

1. **Blob-disjointness check.** After implementation, run the same git blob-set comparison used in M0.3: zero Lythora implementation blobs may match any Glint blob. (Standard licence texts and third-party notices will match by design; whitelist those explicitly.)
2. **Structural spot review.** An independent reviewer (who did not write the code) compares Lythora modules against the specs only, confirming each module's behaviour matches its spec and shows no sign of translation (identical identifier patterns, comment structure, or odd naming residue).
3. **Identity sweep.** Grep for `glint`, `lumen`, and inherited identifiers: zero hits outside `report/` provenance documents and retained attribution files.
4. **Provenance ledger completeness.** Every source file traces to a ledger entry with a spec reference.
5. **Dependency check.** Only approved third-party dependencies (per the dependency policy) are present.

These checks reduce risk and produce evidence; they are not a legal opinion.

## 4. Roles

- **Spec author** (owner or operator): writes product requirements and subsystem specs from approved direction; never reads Glint source.
- **Implementation agent**: writes code from specs; boundary rules in §2.
- **Behavioural observer** (optional, QA): runs Glint as a user, writes behaviour descriptions; output is requirement text, not code.
- **Reviewer**: runs §3 checks; independent of implementation.

## 5. What this governance does not claim

- That process alone establishes legal clean-room status.
- That the retained documents (`README.md`, `THIRD_PARTY_NOTICES.md`, licence texts) are free of any obligations — third-party obligations are tracked in the dependency policy report.
- That behavioural equivalence with Glint is required; Lythora's specs define correct behaviour, and Glint is at most one observation point.