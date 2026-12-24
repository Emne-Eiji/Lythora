# Lythora M0.5 — Licence and Notice Disposition

**Date:** 2026-12-23 · **Operator:** Saffron (Perch) · Workstream E. Documentation decision only; no application-tree edits, no deletions.

## 1. The four inherited licence/provenance files, reviewed

Recall the verified facts (M0.4 reconciliation): `LICENSE`, `LICENSES/MIT-Upstream.txt` are both the standard MIT text with "Copyright (c) 2026 Adham Yasser" (byte-identical blobs, `0367dca4…`); `NOTICE` and `PROVENANCE.md` are Lythora-authored audit-era documents describing the inherited material.

| File | Decision for the final application tree | Reasoning |
|---|---|---|
| `LICENSE` | **Retain as the project licence, with the copyright line rewritten to Lythora** at clean-room completion | MIT is the owner-selected licence for Lythora-authored code. The MIT *text* is standard and not Glint property. The Adham copyright line exists only because the file was inherited; the owner's decision is explicit: do not retain inherited attribution merely because it exists in the old repository. Once no inherited code ships, there is no Glint material to attribute, and a licence naming a third party as copyright holder of Lythora code would be simply wrong |
| `LICENSES/MIT-Upstream.txt` | **Remove from the final application tree** | Its only purpose was preserving the upstream MIT text while inherited code shipped with attribution obligations. With the clean-room decision, no inherited code ships, so the file has no legitimate remaining function. Keeping it would imply an ongoing upstream-licence relationship that the owner's decision ended. It remains in Git history and audit reports where it belongs |
| `NOTICE` | **Rewrite for the post-clean-room state** | As a Lythora-authored document it is retained material, but its current content describes inherited Glint material. The final version states: Lythora is independently implemented; lists retained third-party components and their notices pointers; makes no claim about authorship of inherited material |
| `PROVENANCE.md` | **Rewrite for the post-clean-room state** | Same reasoning: retain the document (it is the provenance record), replace its content with the clean-room provenance story: independent implementation, governance controls, verification results. The historical investigation stays in `report/` (M0.2–M0.4), where historical detail belongs |

## 2. Final licence and notice structure (intended end state)

```
LICENSE                    MIT text, "Copyright (c) 2026 <Lythora copyright holder>" — applies ONLY to
                           Lythora-authored application code
NOTICE                     Independent-implementation statement + third-party component index
THIRD_PARTY_NOTICES.md     Generated from the dependency approval ledger: only components actually
                           retained/shipped, each with its licence, notices, and source-availability
                           statements (per M0.5 compliance report §6)
LICENSES/                  Directory retired unless a retained third-party component requires a
                           bundled licence text (e.g. an OFL font notice); no MIT-Upstream copy
report/                    All historical audit material (M0.2/M0.3/M0.4/M0.5) — retained as the
                           investigation record, explicitly not part of the application's licence surface
```

## 3. Rules the final structure must satisfy (per the assignment)

1. **Lythora's MIT licence applies only to Lythora-authored material.** No inherited file ships, so in practice the licence covers the whole shipped tree — but the document must not claim authorship of anything it did not author; the rewrite states scope plainly.
2. **Third-party notices cover only dependencies/assets actually retained.** Generated from the ledger at release time; nothing inherited from Glint's notices file (M0.4 already established its notices file as research-reference-only).
3. **No document implies Lythora authored inherited Glint material.** The rewritten NOTICE/PROVENANCE say the opposite where relevant: the project began from an inherited tree and was independently reimplemented; the inherited material was not carried into the application.
4. **No unnecessary historical Glint attribution as a code-provenance claim.** Attribution in the *application* tree exists only where a licence actually requires it (third-party components). Statements about Glint's history live in `report/`, which is an audit record, not a code-provenance claim.
5. **Audit reports may retain historical information.** M0.2–M0.5 keep their findings (including names and hashes needed to explain the investigation); they are documentation, published on the documentation-only `review` branch, and are not part of any distributed application.

## 4. Execution timing (not this assignment)

All changes above are **deferred to clean-room completion**: the application tree is not edited now (scope boundary). The sequence at completion: rewrite `LICENSE` copyright line → rewrite `NOTICE`/`PROVENANCE.md` → delete `LICENSES/MIT-Upstream.txt` → regenerate `THIRD_PARTY_NOTICES.md` from the ledger → run the identity sweep (zero `glint`/`lumen` hits outside `report/`). Each step is verifiable by diff.

## 5. Open items

None blocking. One naming input needed from the owner at completion time: the exact copyright-holder string for `LICENSE` (individual name vs project entity). Recorded in the decision record as a deferred input, not a blocker.