# Lythora M0.5.8 — Open Gates and Unverified Items

**Date:** 2026-12-25 · **Operator:** Saffron (Perch) · Carries the M0.5.7 gate inventory forward with one addition: the M0.5.8 wording correction closes nothing new beyond documentation accuracy. **No gate is closed by M0.5.8.** Documentation closure ≠ implementation or runtime acceptance.

## 1. Gates (all remain open; unchanged from M0.5.7 except as noted)

### Rust toolchain and documentation

| # | Gate | Status |
|---|---|---|
| G-R1′ | At toolchain-pinning time: compare the pinned toolchain's actual `Instant` API documentation/behaviour and platform clock implementations against the accepted guarantee wording and platform requirements | **Open** — not performable until a toolchain is selected; unchanged by M0.5.8 |
| G-C1 | Windows: verify the selected Rust/platform API provides QPC-documented semantics. Linux: verify CLOCK_BOOTTIME-equivalent semantics; `std::time::Instant` alone non-compliant on Linux | **Open** |
| G-C1a | Windows power states beyond the documented standby/hibernate/connected-standby set not claimed covered | **Open** |

### IPv6 registry, generator, and CI

| # | Gate | Status |
|---|---|---|
| G-V1 | Policy generator implements the corrected partial-allocation rule (proven numeric containment; fail-closed on ambiguity) | **Open** — specified, not implemented |
| G-V2 | Committed IANA snapshots with recorded hashes (incl. the special-purpose snapshot `2071E0B9…`, re-verified byte-identical 2026-12-25) | **Open** — specified, not committed |
| G-V3 | CI registry-drift detection | **Open** |
| G-V4 | CIDR parser tested with the parse-then-policy vector discipline | **Open** |

### Inherited runtime gates (unchanged)

G-A1 (webview rebind/event ordering), G-A2 (webview 404 retry behaviour), G-A3 (renewal test battery), G-B3 (SSRF classification batteries): **all open**.

## 2. Test specifications — explicitly unexecuted

- P1–P8 (parent-deny suite, carried from M0.5.7 §6 unchanged): **specifications only**.
- The M0.5.6 suites (18 IPv6 + 12 clock): retained, unexecuted.
- M0.5.8 adds no new tests and runs none. **No test in any M0.5.8 document has been run; none is marked passed.**

## 3. Owner gates retained

- **Directed-broadcast residual risk: UNACCEPTED — PENDING EXPLICIT OWNER APPROVAL** (M0.5.5 disposition; untouched).
- Deferred owner decisions unchanged: code-signing certificate budget (first Windows release); Apple developer account (macOS milestone); store packaging (indefinite); `LICENSE` copyright-holder string (clean-room completion); encoder-licensing decision (conditional on M-L1 gate failure).
- **No new owner decision arose from M0.5.8.**

## 4. Unverified assumptions

1. The special-purpose snapshot (Last Updated 2025-10-09) remains stable until the CI drift gate exists; the 2026-12-25 re-verification confirmed byte-identity as of today.
2. The corrected footnote interpretation is a documentation-accuracy statement about IANA's wording; it makes no claim about how any future IANA registry revision might phrase the exception.
3. The blanket-deny rule's application to footnote-bearing rows remains a documented Lythora policy choice; revisiting it would require explicit owner action (not requested, not inferred).

## 5. Documentation closure vs acceptance (explicit separation)

M0.5.8 corrects **one wording clause** (M0.5.7 §3.1's "IETF allocations" characterization) and carries the Rust traceability report forward unchanged. It closes **no** runtime, implementation, CI, generator, or owner gate. All verification listed above remains ahead, to be performed under separate authorization.