# Lythora M0.5 — Clean-Room Implementation Boundary

**Date:** 2026-12-23 · **Operator:** Saffron (Perch) · Clarifies M0.4 Clean-Room Implementation Governance. Documentation-only.

**Wording standard used throughout:** Lythora is an **"independently implemented replacement with documented provenance controls."** No absolute legal clean-room guarantee is made anywhere in this project's documentation.

## 1. Honest statement of what already happened

The historical M0.2/M0.3 audits **necessarily inspected** Glint source code, Git history, manifests, and blobs — that was their purpose (provenance investigation), and it is documented as such. That inspection happened; it cannot be undone, and this document does not pretend otherwise. What the governance controls govern is the **prospective implementation work**: from here forward, no Glint implementation material enters Lythora code.

## 2. The prospective boundary (operational rules)

### 2.1 What implementation agents receive

- Approved Lythora requirements (product scope report, owner decisions).
- Subsystem contracts and specifications (M0.4 target architecture + M0.5 corrections).
- Public technical documentation (MDN, W3C/WHATWG, Tauri/Vite/Rust docs, FFmpeg docs, RFCs).
- Dependency records (approval ledger entries).
- The M0.3/M0.4 file classifications (as evidence of *which* files must not be referenced), not Glint's code itself.

### 2.2 What implementation agents must not do

- Inspect, read, copy, translate, rename, or mechanically transform Glint implementation source — in any language, at any commit, for any purpose during implementation work.
- Use Glint tests, fixtures, or implementation-specific documentation as design input.
- Produce code that is a cosmetic variant of Glint code (renamed identifiers are not independence).

### 2.3 Product-level observations

Behavioural observation of the Glint *application* (running it as a user) may inform requirements, but observations must be expressed as **behaviour and acceptance criteria** ("pressing Space toggles playback; state persists across restart"), never as implementation instructions derived from Glint internals ("the controller stores a cursor in a map keyed by path hash"). The test for the line: could the requirement have been written without ever seeing Glint's code? If yes, it is a valid product-level input.

### 2.4 Traceability

Every unit of new implementation work traces to an approved specification: spec ID → work item → files changed → tests. The provenance ledger (`report/PROVENANCE_LEDGER.md`, created at implementation start) records each entry with its spec reference, external documentation consulted, and date. Untraceable code is not merged.

### 2.5 Provenance checks before acceptance

Before any milestone is accepted:

1. **Copied-code check:** blob-disjointness against the Glint repository (the M0.3 method): zero implementation blobs may match Glint blobs; whitelisted exceptions (standard licence texts, third-party notices) listed explicitly.
2. **Similarity review:** an independent reviewer samples new modules against public documentation patterns and flags suspiciously similar structures (identical identifier schemes, comment cadence, or unusual naming residue) for investigation **before acceptance** — investigate means: determine origin, document it, remediate if borrowed.
3. **Identity sweep:** zero `glint`/`lumen`/inherited-identifier hits outside `report/` and retained attribution documents.
4. **Dependency check:** only ledger-approved dependencies present.

### 2.6 Third-party material

Every third-party dependency or asset has an independently verified licence and provenance record (dependency approval ledger, M0.5 compliance report §4) **before** it enters the tree. "It's on a big registry" is not provenance.

## 3. Roles (unchanged from M0.4, restated for clarity)

- **Spec author:** requirements and contracts; never reads Glint source.
- **Implementation agent:** §2.1 inputs only; §2.2 prohibitions.
- **Behavioural observer (optional QA):** runs the Glint app; writes behaviour descriptions; output is requirement text.
- **Reviewer:** runs §2.5 checks independently of the implementer.

## 4. What this boundary does not claim

- That the process guarantees legal clean-room status (no document in this project claims that).
- That behavioural similarity to Glint is evidence of borrowing (similar products converge; the §2.5 checks look for *copying*, not resemblance).
- That retained documents are obligation-free; third-party obligations are tracked in the ledger.

## 5. Relationship to M0.4 governance

M0.4's governance report remains valid; this document sharpens two points it left soft: (a) it states plainly that historical audit inspection of Glint source occurred and is part of the record, and (b) it makes the pre-acceptance provenance checks (§2.5) mandatory gates rather than recommended practice. Where the two documents differ in emphasis, this one governs prospective implementation work.