# Lythora M0.5.4 — Acceptance Report

**Date:** 2026-12-24 · **Operator:** Saffron (Perch) · Assignment: Final Media Lifecycle and SSRF Policy Corrections. Documentation-only.

## 1. Summary of the two workstreams

- **Workstream A — capability expiry, renewal, and playback continuity.** M0.5.3 defined the bounds (120 s idle / 6 h absolute) but not the player lifecycle around them; the long-pause rationale was self-contradictory (idle expires first), and nothing specified renewal, rebinding, or suspend behaviour. M0.5.4 delivers: a complete capability state machine (issued → active → idle/absolute-expired or explicitly-invalidated → replacement prepared/activated → old released; plus renewal-failed and continuity-unavailable states); the proactive-renewal recommendation (trigger at 5 h 30 m; re-register-first on resume after idle crossing; reactive 404-recovery demoted to safety net); the strict separation of Mechanism 1 (upstream signed-URL refresh — same streamId/capability, no rebind) from Mechanism 2 (local capability renewal — new streamId, new capability, media-element rebind); the full rebind procedure grounded in verified HTML Standard reset semantics (capture → re-register → rebind → wait `loadedmetadata` → restore clamped position → restore intent → confirm → release old); per-class continuity (FullySeekable / PartiallySeekable with typed degradation / SequentialOnly under the **unchanged** M0.5.3 recovery bounds — no loophole); suspend semantics requiring boot-time counting with the platform clock API left as gate G-C1; and 26 test specifications.
- **Workstream B — positive SSRF destination eligibility.** The allow-by-omission residual (M0.5.3 E4) is replaced by policy **`lythora-ssrf-policy-v3`**: an address is eligible only if it **positively** qualifies — IPv4 inside an ALLOCATED/LEGACY /8 of the committed IANA IPv4 Address Space Registry snapshot (2025-10-10), or IPv6 inside `2000::/3` (IPv6 Address Space Registry, 2025-10-23; RFCs 3513/4291) — then special-purpose deny overrides (registries of 2026-12-08 / 2025-10-09) and transition-form denials. Unknown/malformed/unallocated → deny; no residual allow path exists. IPv4 multicast (`224.0.0.0/4`) denial is **restored** (structurally via P2 plus an explicit deny row; the M0.5.3 omission is corrected). The blanket IPv4 `.255` denial is **removed** (directed broadcast is prefix-dependent per RFC 919/922 and not identifiable from destination context; limited broadcast `255.255.255.255/32` retained; residual risk stated honestly). Three-check model, DNS pinning, redirect rules, provider policy, and all M0.5.2 safeguards retained unchanged. 30 + 12 test groups specified.

## 2. Corrections made

| # | Correction | Document |
|---|---|---|
| 1 | Complete capability lifecycle state machine + renewal procedure | Renewal & Continuity Contract |
| 2 | Long-pause rationale corrected; idle-aware resume (re-register-first) | Renewal contract §1, §5 |
| 3 | Mechanism 1 vs Mechanism 2 separated | Renewal contract §3 |
| 4 | Media-element rebind + position/intent restoration per stream class | Renewal contract §6–§7 |
| 5 | Suspend/boot-time clock semantics required; API left as gate | Renewal contract §9 |
| 6 | Positive eligibility policy v3 (no allow-by-omission) | Positive IP Destination Eligibility Policy |
| 7 | IPv4 multicast denial restored | IP Range and Broadcast Corrections §1 |
| 8 | Blanket `.255` denial removed; limitation stated | IP Range and Broadcast Corrections §2 |
| 9 | Reproducible table generation + CI drift + honest residual-latency statement | Positive policy §5 |
| 10 | Clause-level supersession map; 20 non-regression confirmations | Cross-Document Supersession Map |

## 3. Source references and retrieval dates (all retrieved 2026-12-24)

- WHATWG HTML Standard §4.8.11 Media elements (Living Standard, page header: last updated 2026-12-21): https://html.spec.whatwg.org/multipage/media.html — reset-on-source-change, error events, seeking readiness.
- IANA IPv4 Address Space Registry (Last Updated 2025-10-10; TXT snapshot fetched, 44,502 bytes): https://www.iana.org/assignments/ipv4-address-space/ipv4-address-space.xhtml — 224/8–239/8 RESERVED/Multicast; per-/8 ALLOCATED/LEGACY status.
- IANA IPv4 Special-Purpose Address Registry (Last Updated 2026-12-08; TXT fetched, 7,859 bytes): https://www.iana.org/assignments/iana-ipv4-special-registry
- IANA IPv6 Address Space Registry (Last Updated 2025-10-23; TXT fetched): https://www.iana.org/assignments/ipv6-address-space/ipv6-address-space.xhtml — `2000::/3` Global Unicast; `4000::/3` Reserved.
- IANA IPv6 Special-Purpose Address Registry (Last Updated 2025-10-09; TXT fetched, 7,299 bytes): https://www.iana.org/assignments/iana-ipv6-special-registry
- RFC 6890, RFC 4291, RFC 3513, RFC 5771, RFC 919/922: https://datatracker.ietf.org/doc/html/rfc6890 (+ peers)
- Linux `clock_gettime(2)` (CLOCK_MONOTONIC vs CLOCK_BOOTTIME suspend semantics): https://man7.org/linux/man-pages/man2/clock_gettime.2.html
- Rust `std::time::Instant`: https://doc.rust-lang.org/std/time/struct.Instant.html
- OWASP SSRF Prevention Cheat Sheet: https://cheatsheetseries.owasp.org/cheatsheets/Server_Side_Request_Forgery_Prevention_Cheat_Sheet.html

## 4. Supersession map summary

See `Lythora_M0.5.4_Cross_Document_Supersession_Map.md`: 7 Workstream-A clauses (A1–A7) and 6 Workstream-B clauses (B1–B6) mapped with replace/retain dispositions; 20 non-regression confirmations (N1–N20) including the explicit statement that the **M0.5.3 SequentialOnly recovery contract remains accepted and unchanged**. Historical M0.5.2/M0.5.3 files were not edited.

## 5. Test specifications written (none run)

- Renewal contract §10: 26 tests (pause/resume both sides of 120 s; absolute expiry; proactive and reactive renewal; probe rejection; in-flight crossing; streamId/capability separation; upstream-refresh non-rotation; rebind sequence; per-class restoration; SequentialOnly bounds and no-loophole; restart non-regression; renewal failure/supersession/concurrency/shutdown; sleep past both bounds; wall-clock jumps; stale events).
- Positive policy §7: 30 groups (eligible/unallocated/special-purpose/multicast/broadcast/documentation/benchmarking; boundaries; `.255` eligibility; mapped/compatible/transition forms; zones; malformed; mixed DNS; rebinding; redirects; provider interactions; version mismatch; stale snapshot; overlap precedence; generator reproducibility).
- Broadcast corrections §3: B1–B12 (multicast first/last/mid; boundaries; eligible `.255`; limited broadcast; mapped forms; provider-host-with-multicast; regressions against M0.5.2 rows and heuristic-resurfacing scan).
- **All specifications are labelled unexecuted. No test is marked passed.**

## 6. Cross-document consistency result

Passed: numerical values (120 s, 6 h, 5 h 30 m, 15 s, 64 MiB/30 s/2/1, 5 hops, policy v3) and terminology (bearer capability URL; idle vs absolute vs explicit invalidation; Mechanism 1 vs 2; fail-closed usage) verified consistent across all seven documents (supersession map §2 matrix). "Fail-closed" is used only where no residual allow path exists.

## 7. Open gates

G-A1…A3 (runtime rebind/renewal batteries), G-B1…B3 (CI drift; full classification batteries), G-C1…C5 (clock API; scheduler; generator; ledger; provider policy). All open; listed in the Open Gates document.

## 8. Owner decisions

**None required.** Deferred set unchanged (code-signing, Apple account, store, LICENSE string, conditional encoder licensing).

## 9. Scope compliance

- **No application implementation performed.** Documentation only.
- **No tests, builds, or prototypes run.** Every test item is a specification.
- **No source/configuration/dependency/toolchain changes.**
- **No historical report modified;** M0.5.3 SequentialOnly contract untouched.
- **No app branch, no M0 bootstrap, no external contact.**

## 10. Publication and hash-verification results

Completed at publication; see the completion handoff for commit SHA, parent SHA (`5bc6ae817f9559817e4b11f47d2005ee9446a953` expected as parent), and 7/7 SHA-256 verification results.

**M0.5.4 documentation complete. Stopped per assignment; awaiting owner review. No implementation authorized.**