# Lythora M0.5.3 — Acceptance Report

**Date:** 2026-12-24 · **Operator:** Saffron (Perch) · Assignment: Final Contract Closure (capability lifetime, SSRF address policy, sequential recovery). Documentation-only.

## 1. Summary of the three corrections

- **A — Capability URL lifetime.** M0.5.2 defined only a 120 s inactivity timeout, which activity could extend indefinitely. M0.5.3 separates three concepts — **idle timeout** (120 s, unchanged; only accepted requests refresh it), **absolute lifetime** (engineering default **6 h** from issuance; activity never extends it), and **explicit invalidation** (release/supersede/shutdown/rotation; immediate and terminal) — with precise timer semantics (admission-time evaluation, monotonic clock, strict `<`, no revival, in-flight requests may complete, upstream refresh does not rotate the capability) and 14 test specifications. Bearer-credential status restated; hygiene consolidated; no Origin authorization reintroduced.
- **B — SSRF address classification.** The "Everything else — Allow" rows are removed. Replacement: fail-closed eligibility (E1 well-formed ∧ E2 inside no IANA special-purpose block per the shipped versioned table ∧ E3 not a transition/translation carrier ∧ E4 eligible only combined with provider destination authorization); unknown/malformed → deny. Registries re-verified **2026-12-24** (IPv4 updated 2026-12-08, IPv6 updated 2025-10-09); key verified fact: several special-purpose entries are Globally Reachable = True, so no registry column grants allowance — every registered block denies. Policy bumped to **`lythora-ssrf-policy-v2`**, generated from IANA machine-readable snapshots with a CI drift gate; the registries' inability to positively classify all remaining space is stated as a limitation with the fail-closed response. Three-check model, DNS/connection safeguards, and provider policy retained unchanged. 12 test groups specified.
- **C — SequentialOnly restart semantics.** The contradictory M0.5.2 parenthetical ("re-buffer from 0 … for any position the user can reach") is replaced. **Restart from beginning** = discard position, reset to zero, fresh attempt — explicitly not a recovery and never re-downloads toward the old position. **Cancel** = abort, release, terminal `Failed{RecoveryCancelled}`, no hidden retry. Three operations (recovery / restart / user-confirmed retry) are distinct in definition, state machine, logs, and UI; all M0.5.2 bounds retained verbatim (64 MiB / 30 s / 2 attempts / 1 concurrent / paused / progress); 10 test specifications including the traffic-counter assertion that restart never initiates prefix re-download.

## 2. Files created (seven, in `report/M0.5.3/`)

1. `Lythora_M0.5.3_Capability_Lifetime_and_Expiry_Contract.md`
2. `Lythora_M0.5.3_SSRF_Address_Classification_and_Policy.md`
3. `Lythora_M0.5.3_Sequential_Recovery_Semantics.md`
4. `Lythora_M0.5.3_Cross_Document_Supersession_Map.md`
5. `Lythora_M0.5.3_Decision_and_Traceability_Record.md`
6. `Lythora_M0.5.3_Open_Gates_and_Unverified_Items.md`
7. `Lythora_M0.5.3_Acceptance_Report.md` (this document)

Each is independently readable; every superseded M0.5.2 clause is mapped in the supersession-map document.

## 3. Source references (retrieved 2026-12-24 unless noted)

- IANA IPv4 Special-Purpose Address Registry (last updated 2026-12-08): https://www.iana.org/assignments/iana-ipv4-special-registry
- IANA IPv6 Special-Purpose Address Registry (last updated 2025-10-09): https://www.iana.org/assignments/iana-ipv6-special-registry
- RFC 6890 (Special-Purpose IP Address Registries; column semantics): https://datatracker.ietf.org/doc/html/rfc6890
- RFC 9110 (HTTP Range semantics; basis for SequentialOnly constraints): https://datatracker.ietf.org/doc/html/rfc9110
- OWASP SSRF Prevention Cheat Sheet (blocklist/allowlist posture; DNS-rebinding guidance): https://cheatsheetseries.owasp.org/cheatsheets/Server_Side_Request_Forgery_Prevention_Cheat_Sheet.html
- Inherited unchanged from M0.5.2 (verified there): MDN Origin header; WHATWG Fetch/HTML standards; FFmpeg docs (encoder feasibility).

## 4. Cross-document consistency results

- Supersession map (§4 of the map document) covers every mapped clause with replace/clarify classification.
- Terminology check passed: idle timeout ≠ absolute lifetime; expiry ≠ invalidation; address eligibility ≠ hostname authorization; public IP never described as safe; restart never implies resume; recovery limits numerically identical across documents (64 MiB / 30 s / 2 / 1).
- No accepted M0.5.2 decision was reopened; the registry re-fetch confirmed (did not contradict) M0.5.2's deny rows; no new material-defect evidence requiring owner stop.
- Historical documents M0.2–M0.5.2 untouched (verified by staged-diff scope before commit).

## 5. Outstanding owner decisions

Unchanged deferred set only: code-signing budget, Apple account, store packaging, `LICENSE` copyright string, and the conditional encoder-licensing decision. **No new owner decision arose from M0.5.3.**

## 6. Runtime and implementation gates still open

Eight runtime gates (G1–G8) and six implementation gates (I1–I6) are listed in the Open Gates document; all remain open. None was closed by this milestone.

## 7. Explicit statements

- **No implementation was performed.** All work is documentation under `report/M0.5.3/`.
- **No tests, builds, or prototypes were run.** Every test item in these reports is a specification.
- **No security effectiveness is claimed** for any policy or contract; they are designs pending verification.
- **No legal conclusion** is made; licence statements remain subject to the dependency ledger.
- **No Git state change** beyond the authorized publication commit on `review`; no `app` branch; `main` untouched; no M0.2–M0.5.2 file modified.

## 8. Publication and verification details

To be completed at publication (see the handoff for commit SHA, parent SHA, and 7/7 SHA-256 verification results).

**M0.5.3 complete. Stopped per assignment; awaiting owner review. Do not begin M0.**