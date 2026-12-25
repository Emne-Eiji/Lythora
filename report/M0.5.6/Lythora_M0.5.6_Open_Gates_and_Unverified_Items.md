# Lythora M0.5.6 — Open Gates and Unverified Items

**Date:** 2026-12-25 · **Operator:** Saffron (Perch) · Consolidates every gate and unverified assumption remaining after M0.5.6. Documentation closure ≠ implementation or runtime acceptance: **every gate below remains open** until separately authorized and performed.

## 1. IPv6 registry and prefix-generation gates

| # | Gate | Specified in | Status |
|---|---|---|---|
| G-V1 | Policy generator implements the corrected partial-allocation rule (proven numeric containment; disjoint prefixes never children; ambiguous notes fail closed) | Containment report §4 | **Open** — generator does not exist; specified future artifact |
| G-V2 | Committed IANA snapshots (six registries incl. the IPv6 Global Unicast Address Assignments snapshot `D576AA17…`) with recorded hashes | Containment report §2; M0.5.5 IPv4 reconciliation §5 | **Open** — snapshots not committed; M0.5.6 re-verified the source is unchanged, but no artifact exists in the repository |
| G-V3 | CI registry-drift detection (snapshot diff fails the build) | M0.5.5 positive policy §5; retained | **Open** — no CI exists |
| G-V4 | CIDR parser independently tested with the malformed/valid-vector discipline of the containment report §5–§6 (parse-success-before-policy tests) | Containment report §6 tests 11–14 | **Open** — implementation gate |

## 2. CIDR containment and parser test specifications (all unexecuted)

Containment report §6: 18 test specifications (containment arithmetic, boundary pairs, independent assessment of the eleven disjoint prefixes, mapped-form parse-then-deny, malformed separation, gap denial, deny precedence, mixed DNS). Clock report §5: 12 clock test specifications. **None executed; none marked passed.**

## 3. Rust Instant public API documentation limitations

| # | Item | Status |
|---|---|---|
| G-R1 | The fetched documentation page exposed no explicit version banner; quotations are from the current stable-channel page retrieved 2026-12-25. If a future Rust version changes the documented wording, the contract text must be re-verified | **Open** (documentation-verification gate) |
| G-R2 | Platform mappings (Windows QPC-family, Linux CLOCK_MONOTONIC) remain implementation observations; the documentation itself warns behaviour varies across platforms and versions | **Open** until G-C1 verification |

## 4. Windows clock mapping gate

**G-C1 (Windows):** verify the selected Rust/platform API provides QPC-documented semantics (monotonic, system-time independent, suspend-inclusive for standby/hibernate/connected standby). **Open.**
**G-C1a:** Windows power states beyond the documented standby/hibernate/connected-standby set are not claimed covered. **Open.**

## 5. Linux clock mapping gate

**G-C1 (Linux):** the security clock must use CLOCK_BOOTTIME-equivalent semantics; `std::time::Instant` alone is non-compliant on Linux (current std mapping is CLOCK_MONOTONIC, an implementation detail). Verify the selected API/FFI/crate against man-page semantics. **Open.**

## 6. Runtime verification gates (inherited, unchanged)

G-A1 (webview rebind/event ordering), G-A2 (webview 404 retry behaviour), G-A3 (renewal test battery), G-B3 (SSRF classification batteries) — all from M0.5.4/M0.5.5, all **open**; M0.5.6 does not close or alter them.

## 7. Affected tests — explicitly unexecuted

- IPv6 containment tests 1–18 (new suite; supersedes M0.5.5 IPv6 tests 1–20 in the affected areas).
- Clock tests 1–12 (retained suite; test 7 re-worded).
- All are **specifications only**. No test in any M0.5.6 document has been run.

## 8. Owner gates retained

- **Directed-broadcast residual risk: UNACCEPTED — PENDING EXPLICIT OWNER APPROVAL** (M0.5.5 disposition; unchanged; dependent implementation work remains gated on it).
- Deferred owner decisions unchanged: code-signing certificate budget (first Windows release); Apple developer account (macOS milestone); store packaging (indefinite); `LICENSE` copyright-holder string (clean-room completion); encoder-licensing decision (conditional on M-L1 gate failure).

## 9. Documentation closure vs acceptance (explicit separation)

M0.5.6 closes **documentation** defects: the false `2001::/23` containment model, the malformed mapped-form test vector, the partial-allocation generator rule, and the overstated Rust Instant API guarantee. It does **not** close any runtime, implementation, CI, or owner gate above. IPv6 destination classification, CIDR parser behaviour, generator correctness, Rust Instant runtime behaviour, and platform clock mapping all remain unverified until the gates are performed under separate authorization.

## 10. Remaining assumptions

1. The IANA snapshot remains stable between the 2026-12-25 retrieval and implementation time (CI drift gate is the control).
2. Listed ALLOCATED status establishes IANA-level allocation, not per-address assignment or reachability (bounded claim retained).
3. The hextet-level containment arithmetic used in this milestone is analysis-only; the production parser must pass the §6 test discipline before it is trusted.