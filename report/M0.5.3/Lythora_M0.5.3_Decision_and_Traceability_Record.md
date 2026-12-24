# Lythora M0.5.3 — Decision and Traceability Record

**Date:** 2026-12-24 · **Operator:** Saffron (Perch) · Consolidates M0.5.3 decisions and traces every correction to its source documents. Documentation-only. These reports are drafts for owner review, not authoritative approvals.

Classification key: **[OWNER]** owner-approved · **[TECH]** technical decision under existing owner-approved constraints · **[DEFAULT]** engineering default (adjustable at implementation without contract change) · **[GATE]** runtime/implementation gate · **[DEFERRED]** deferred owner decision.

## 1. Correction A — Capability lifetime (decision record)

- **[TECH]** Three distinct lifetime concepts defined and never interchanged: **idle timeout** (max gap without an accepted request; 120 s, unchanged from M0.5.2), **absolute lifetime** (max from issuance regardless of activity), **explicit invalidation** (release, supersession, shutdown, rotation — event-driven, immediate).
- **[DEFAULT]** Absolute lifetime = **6 hours (21,600 s)** from issuance. Rationale (engineering reasoning, not measured): covers any realistic single session including long films and long open-but-paused periods, while bounding worst-case leaked-URL exposure; shorter would force mid-session re-registration complexity with no security gain; longer widens exposure with no product benefit. Adjustable at implementation provided it exceeds the longest expected single-session playback.
- **[TECH]** Timer semantics: admission-time evaluation against three conditions (capability matches; within absolute bound; within idle bound); only **accepted** requests refresh the idle timer; rejected requests never mutate timers; in-flight requests admitted before expiry may complete after it; expiry blocks new admissions immediately (no grace); monotonic clock with strict `<` comparison; **no revival** — expiry/invalidation is terminal, new capability requires new registration; **upstream refresh under a stable streamId does not rotate or reset the capability** (the WebView holds the fixed URL; rotation mid-stream is impossible by construction).
- **[TECH]** Credential hygiene consolidated: never log the full capability URL or value; never in error messages, analytics, crash reports, diagnostics; never persisted; minted once, held only by the playback core.
- **[TECH]** Bearer status restated: possession grants access within scope and validity; model not weakened; no Origin-based authorization reintroduced.
- 14 test specifications written (capability contract §6). **None run** — specifications only.

## 2. Correction B — SSRF address classification (decision record)

- **[TECH]** Allowance-by-omission ("Everything else — Allow") **removed**. Replacement: fail-closed eligibility rules E1–E4 (well-formed; inside no IANA special-purpose registry block per the shipped versioned table; not a transition/translation carrier; eligible only in combination with provider destination authorization). Unknown/malformed/unclassifiable → deny.
- **[TECH]** Registry evidence re-verified **2026-12-24**: IPv4 registry last updated 2026-12-08; IPv6 registry last updated 2025-10-09. Key verified fact recorded: several special-purpose entries carry **Globally Reachable = True** (IPv4 PCP/TURN anycasts, AS112, AMT, DDA; IPv6 anycasts, AMT, AS112-v6, ORCHIDv2, DETs, DDA, NAT64) — globally reachable does not mean safe to contact, so no registry column is used for allowance; **every** registry entry denies.
- **[TECH]** Registry-property semantics distinguished (Source / Destination / Forwardable / Globally Reachable / Reserved-by-Protocol are independent booleans per RFC 6890 and the registry pages); Lythora consults destination eligibility only, and denies every registered block regardless of columns.
- **[TECH]** Stated limitation (per assignment): the registries support a complete *deny* classification but **not** a positive *allow* classification of all remaining space; the fail-closed alternative (E1–E4 + narrow check B) is the response; no registry semantics invented.
- **[TECH]** Policy version bumped to **`lythora-ssrf-policy-v2`**; table generated from IANA machine-readable snapshots (XML/CSV/TXT per the registry pages), generator + snapshot committed; CI diff gate fails the build on registry drift; unknown new ranges rely on the CI gate + narrow provider allowlist until a reviewed policy update ships; the application denies anything unclassifiable at runtime.
- **[TECH]** Three-check model, DNS/connection procedure (resolve-all/fail-closed-mixed, IP pinning, Host/SNI preservation, no second DNS, per-hop redirect revalidation, 5-hop cap, no pooling, no proxy env, no Happy Eyeballs), provider suffix policy (evidence-driven, no speculative hosts), and error hygiene: **all retained unchanged** from M0.5.2 report 2.
- 12 test groups specified (SSRF contract §8), including boundary addresses, transition forms, rebinding, stale-policy and version-mismatch cases. **None run.**

## 3. Correction C — SequentialOnly recovery semantics (decision record)

- **[TECH]** The contradictory M0.5.2 restart wording is **replaced**. Three operations are now distinct in definition, state machine, logs, and UI: **recovery to the preserved position** (bounded re-buffer), **restart from beginning** (discard position, reset to 0, fresh attempt — explicitly not a recovery), **user-confirmed retry after exhaustion** (one more bounded recovery attempt).
- **[TECH]** "Restart from beginning" defined precisely: discard previous position; reset to zero; new attempt from start; no re-buffering toward the old position; never represented as recovery success. "Cancel" defined precisely: abort network, release resources, terminal `Failed{RecoveryCancelled}`, no hidden retry.
- **[DEFAULT]** All M0.5.2 bounds retained verbatim: 64 MiB prefix, 30 s per attempt, 2 automatic attempts, 1 concurrent, paused during recovery, progress shown. Optional "try to resume" action is bounds-checked and refused with a clear explanation when the position exceeds limits.
- **[TECH]** Complete state-transition table written (success, restart, cancel, retry, exhaustion, out-of-range, supersession, shutdown). Invariant: **no automatic unbounded retry path exists**; restart never triggers prefix re-download toward the old position (asserted by test).
- 10 test specifications written (recovery semantics §5), including the key assertion that restart traffic from byte 0 equals only forward-playback consumption. **None run.**

## 4. Traceability summary

| Correction | Source finding | Governing M0.5.3 document | Superseded M0.5.2 clauses | Status |
|---|---|---|---|---|
| A | M0.5.2 capability contract lacked an absolute lifetime; idle-timeout-only expiry could be extended indefinitely | `Lythora_M0.5.3_Capability_Lifetime_and_Expiry_Contract.md` | Report 1 §2 lifetime row, §4 expiry wording | Closed (specification); runtime gates open |
| B | M0.5.2 SSRF tables ended in allow-by-omission | `Lythora_M0.5.3_SSRF_Address_Classification_and_Policy.md` | Report 2 §2 allowance rows; policy v1 → v2 | Closed (specification); implementation/CI gates open |
| C | M0.5.2 restart wording contradicted bounded recovery | `Lythora_M0.5.3_Sequential_Recovery_Semantics.md` | Report 5 §4 parenthetical, §5 option bundling | Closed (specification); runtime gates open |

Full clause-level mapping: `Lythora_M0.5.3_Cross_Document_Supersession_Map.md`.

## 5. Outstanding owner decisions (unchanged deferred set; none new)

- **[DEFERRED]** Code-signing certificate budget (first Windows release).
- **[DEFERRED]** Apple developer account (macOS milestone).
- **[DEFERRED]** Store packaging (indefinite).
- **[DEFERRED]** `LICENSE` copyright-holder string (clean-room completion).
- **[DEFERRED, conditional]** Encoder licensing — only if both candidate variants fail the M-L1 gate.
- No M0.5.3 correction required a new owner decision; all three were resolvable from existing approved constraints and primary-source evidence.

## 6. What this record does not claim

No implementation. No tests run. No runtime behaviour verified. No dependency approved. No security effectiveness proven. No legal conclusion. Wording standard retained: "independently implemented replacement with documented provenance controls."