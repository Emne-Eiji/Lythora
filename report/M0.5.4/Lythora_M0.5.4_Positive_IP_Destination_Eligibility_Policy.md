# Lythora M0.5.4 — Positive IP Destination Eligibility Policy

**Date:** 2026-12-24 · **Operator:** Saffron (Perch) · **Supersedes:** `report/M0.5.3/Lythora_M0.5.3_SSRF_Address_Classification_and_Policy.md` §2 (eligibility rules E1–E4, whose E4 residual guarantee was allow-by-omission in combination with check B) and the policy version `lythora-ssrf-policy-v2`. M0.5.3 preserved unmodified. The three-check model, DNS/connection procedure, provider destination policy, and error hygiene from M0.5.2 report 2 / M0.5.3 §6 are **retained unchanged**. Documentation-only; not implemented, not tested, not proven effective.

This document is complete and independently readable. Companion: `Lythora_M0.5.4_IP_Range_and_Broadcast_Corrections.md` (multicast restoration + `.255` removal) — referenced here, not duplicated.

---

## 1. The defect being corrected

M0.5.3 removed the literal "Everything else — Allow" wording but its E4 rule still accepted any well-formed address that (a) fell in no shipped special-purpose deny row and (b) belonged to a provider-authorized hostname. That is allow-by-omission with a hostname backstop:

- A **newly registered** IANA special-purpose range passes the shipped table until a CI/policy update ships (M0.5.3 §4 admits this).
- Provider hostname authorization proves the *hostname* was resolver-authorized; it says nothing about whether the *resolved address* is globally allocated, unicast, or even routable.
- "Absent from a deny table" was never a positive qualification.

M0.5.4 replaces omission-based allowance with a **positive eligibility condition** derived from authoritative allocation registries.

## 2. Authoritative sources (retrieved 2026-12-24; snapshot dates as printed by IANA)

| Source | URL | Registry "Last Updated" | Role in policy |
|---|---|---|---|
| IANA IPv4 Address Space Registry | https://www.iana.org/assignments/ipv4-address-space/ipv4-address-space.xhtml (TXT fetched: 44,502 bytes) | **2025-10-10** | **Positive IPv4 allocation set**: per-/8 status ALLOCATED / LEGACY / RESERVED |
| IANA IPv4 Special-Purpose Address Registry | https://www.iana.org/assignments/iana-ipv4-special-registry (TXT fetched: 7,859 bytes) | **2026-12-08** | Deny overrides within/adjacent to allocated space |
| IANA IPv6 Address Space Registry | https://www.iana.org/assignments/ipv6-address-space/ipv6-address-space.xhtml (TXT fetched) | **2025-10-23** | **Positive IPv6 eligibility**: `2000::/3` = Global Unicast (RFC 3513/4291); `4000::/3` Reserved; `fc00::/7` ULA; `fe80::/10`; `ff00::/8` |
| IANA IPv6 Special-Purpose Address Registry | https://www.iana.org/assignments/iana-ipv6-special-registry (TXT fetched: 7,299 bytes) | **2025-10-09** | Deny overrides |
| RFC 6890 (Special-Purpose registries; column semantics) | https://datatracker.ietf.org/doc/html/rfc6890 | — | Semantics of Source/Destination/Forwardable/Globally Reachable/Reserved-by-Protocol |
| RFC 4291 (IPv6 addressing; global unicast definition) | https://datatracker.ietf.org/doc/html/rfc4291 | — | `2000::/3` global-unicast basis |
| RFC 3513 (IPv6 global unicast / 4000::/3 reserved) | https://datatracker.ietf.org/doc/html/rfc3513 | — | Historical basis for the /3 split |
| OWASP SSRF Prevention Cheat Sheet | https://cheatsheetseries.owasp.org/cheatsheets/Server_Side_Request_Forgery_Prevention_Cheat_Sheet.html | — | Blocklist+allowlist posture; DNS-rebinding guidance (retained from M0.5.3) |

Verified observations from the fetched data (2026-12-24):

- The IPv4 Address Space Registry lists all 256 /8 blocks with status; **226 lines carry ALLOCATED or LEGACY**, 60 carry RESERVED. Blocks `224/8` through `239/8` are **all RESERVED (Multicast)** — this is the authoritative basis for the multicast denial restored in the companion report.
- The registry's own note: allocations are "to various registries … to manage for particular purposes"; status is per-/8, and the registry does **not** enumerate individual assigned addresses.
- The IPv6 Address Space Registry states `2000::/3` Global Unicast [RFC 3513; RFC 4291] and `4000::/3` Reserved by IETF; IANA's unicast assignments within `2000::/3` are limited (the registry notes assignments are currently limited), meaning the registry defines the *eligible space*, not per-address allocations.
- The special-purpose registries do **not** claim to enumerate everything outside global unicast; M0.5.3 §3's limitation stands and is now handled by the positive rule rather than papered over.

## 3. Positive destination-eligibility algorithm (policy `lythora-ssrf-policy-v3`)

An address is an eligible upstream destination **only if every rule below passes**. Anything failing, unknown, malformed, or unclassifiable is **denied** (fail-closed, in the strict sense: there is no residual allow path).

### P1 — Well-formed parse

Valid IPv4 dotted-quad or IPv6 literal per RFC 4291/URL parsing. Malformed text, embedded zones (`%zone`), non-address input → **deny** (`AddressDenied{malformed}`).

### P2 — Positive allocation qualification (the new core rule)

- **IPv4:** the address's /8 must carry status **ALLOCATED** or **LEGACY** in the committed IANA IPv4 Address Space Registry snapshot. RESERVED /8 blocks (including all of `224/8`–`239/8` multicast, `0/8`, `127/8`, `240/8`, `255.255.255.255/32`) → **deny**. Addresses in /8s the snapshot does not list as ALLOCATED/LEGACY → **deny** (unallocated space fails closed).
- **IPv6:** the address must lie within **`2000::/3`** (Global Unicast per the registry and RFCs 3513/4291). Everything outside — `::/128`, `::1/128`, `4000::/3`, `fc00::/7`, `fe80::/10`, `ff00::/8`, and all other blocks — → **deny**.
- This is a **positive** condition: acceptance requires proven membership in allocated/global-unicast space, not mere absence from a deny list.

### P3 — Special-purpose deny overrides (applied on top of P2)

Even inside P2-eligible space, deny any address falling in **any** block of the committed IANA IPv4/IPv6 Special-Purpose Address Registry snapshots. (Examples inside eligible space: IPv4 `100.64.0.0/10`, `192.0.2.0/24`, `198.18.0.0/15`, `198.51.100.0/24`, `203.0.113.0/24`, the `192.0.0.x` protocol assignments, AS112/AMT/DDA blocks; IPv6 `2001:db8::/32`, `2001:2::/48`, `3fff::/20` — which lies inside `2000::/3` — `5f00::/16`, `2001:30::/28`, `100::/64`, anycast blocks, etc.) Every registry entry denies regardless of its column values; no column (including "Globally Reachable") grants allowance (M0.5.3 §3 finding retained: several special-purpose entries are Globally Reachable = True).

### P4 — Transition/translation and embedded-IPv4 forms

Deny outright: IPv4-mapped (`::ffff:0:0/96`), IPv4-compatible (`::/96`), 6to4 (`2002::/16`), Teredo (`2001::/32`), NAT64 (`64:ff9b::/96`, `64:ff9b:1::/48`), ORCHID forms. Rationale (M0.5.3 E3 retained): embedded/translated IPv4 semantics add a second classification surface with no legitimate media-CDN need. Note `3fff::/20` (Documentation) and `2002::/16` both sit inside `2000::/3` and are caught by P3/P4 respectively.

### P5 — Combination with the other two checks

Address eligibility (P1–P4) is **check C** of the three-check model. It does not substitute for, and is not substituted by:

- **Check A — resolver provenance:** only approved resolver flows (pinned yt-dlp pipeline; local-file validation) may create remote registrations.
- **Check B — provider destination authorization:** the destination hostname must match the versioned provider policy (label-boundary suffixes; evidence-driven; no speculative CDN hosts; fail-closed on unlisted hosts).

**All three must pass.** A P2-eligible address under an unapproved hostname is denied; an approved hostname resolving to a P2-ineligible or P3-denied address is denied. No check authorizes on behalf of another.

### Deny default and unclassifiable inputs

Any input that cannot be positively qualified by P1–P4 — including addresses in registry space the committed snapshot does not cover, ambiguous parse results, and policy-table parse errors — is **denied** with a typed reason. The word "fail-closed" is used here only because no residual allow path exists: eligibility requires positive proof.

## 4. Directed broadcast: honest limitation (companion report covers the correction)

Whether an IPv4 address is a **directed broadcast** depends on its network prefix and host bits (RFC 919/922 subnet broadcast semantics). The destination context available to Lythora (a resolved address, no remote subnet prefix) **cannot** establish directed-broadcast status. M0.5.3's blanket `x.y.z.255` denial is removed (companion report): a valid globally allocated unicast address ending in `.255` (e.g. within an ALLOCATED /8, not in any special-purpose block) is **not** denied for that reason. `255.255.255.255/32` (limited broadcast) remains denied by P2 (RESERVED /32 in the address-space registry) and P3. **Limitation stated:** directed broadcasts inside allocated space are not individually identifiable from destination context; the residual risk is bounded because such an address would have to belong to a hostname that already passed check B, and no known media CDN resolves to subnet-broadcast addresses. This is recorded as an accepted, bounded residual risk — not a solved classification.

## 5. Policy table generation, versioning, and drift

- **Version:** `lythora-ssrf-policy-v3` (2026-12-24). Replaces v2; v1 historical.
- **Committed inputs (machine-readable, reproducible):**
  1. IANA IPv4 Address Space Registry snapshot (TXT/CSV/XML per the registry's Available Formats), snapshot date 2025-10-10.
  2. IANA IPv4 Special-Purpose Registry snapshot, 2026-12-08.
  3. IANA IPv6 Address Space Registry snapshot, 2025-10-23.
  4. IANA IPv6 Special-Purpose Registry snapshot, 2025-10-09.
- **Generation procedure (committed with the policy):** a generator script reads the four snapshots, normalizes every prefix to canonical CIDR form (network address + length; IPv6 compressed per RFC 5952), and emits:
  - `eligible_v4_prefixes`: the set of /8s with status ALLOCATED or LEGACY;
  - `eligible_v6_prefix`: the single `2000::/3`;
  - `deny_overrides`: every special-purpose block from both special-purpose registries, plus the explicit transition list (P4);
  - metadata: source URLs, snapshot dates, generator version, policy version.
  The generator and its inputs are committed; regeneration from the same inputs is deterministic (test 30).
- **Precedence and overlap:** deny overrides (P3/P4) always win over eligibility (P2); within P3, the most-specific (longest-prefix) block applies for naming/diagnostics only — the decision is deny regardless. Eligibility is membership testing against the committed sets, never substring or heuristic matching.
- **Versioning rules:** any registry delta that changes eligibility or deny sets bumps the policy version; provider destination policy (check B) versions independently and never affects address eligibility.
- **CI drift detection (implementation gate G-B1):** CI fetches the four registries and diffs against the committed snapshots; any delta **fails the build** until the policy is reviewed, re-versioned, and re-committed. CI failure conditions: snapshot mismatch, generator non-reproducibility, deny-override loss.
- **Honest residual update-latency risk:** a CI check cannot protect an **already-released** application. Between a registry change and the next app update, the shipped table is stale. The runtime policy remains conservative in exactly the ways that matter: P2 requires positive allocation membership (new *eligible* allocations are excluded until review — conservative direction), and P3/P4 deny lists only ever grow (new *special-purpose* designations are the risky direction, and those addresses would additionally have to pass check B's narrow hostname allowlist to be contacted at all). A newly designated special-purpose range reachable only through an approved provider hostname is the residual exposure window; it is stated, bounded, and mitigated by release cadence — not claimed solved.

## 6. What this policy does not do (explicit)

- Does not use any language-runtime `is_global`-style helper. No such helper's data source, version, or IPv4/IPv6 coverage has been verified against these registries; using one unverified would repeat the omission-based mistake. (If an implementation ever adopts one, its exact version/data/semantics must be verified against the committed snapshots first — gate G-B2.)
- Does not treat "Globally Reachable = True" registry entries as safe (they include anycast/relay/translation infrastructure — M0.5.3 §3 verified facts retained).
- Does not claim exhaustiveness of any registry beyond what each registry claims: the IPv4 address-space registry claims per-/8 allocation status (used as such); the special-purpose registries claim special-purpose designations (used as deny overrides); neither claims to enumerate every routable or every unsafe address.
- Does not make legal conclusions.

## 7. Test specifications (30 groups; specifications only — none run)

1. Eligible IPv4: representative addresses from ALLOCATED/LEGACY /8s (e.g. `8.8.8.8`-class, `1.1.1.1`-class, LEGACY `3.x`, `13.x`) → eligible (subject to P3).
2. IPv4 RESERVED /8s: `0.1.2.3`, `127.0.0.1`, `240.1.2.3`, `255.255.255.255` → denied.
3. Every P3 deny row (first/mid/last address) → denied, with the registry name in the typed reason.
4. IPv4 private/shared/loopback/link-local: `10.0.0.1`, `172.16.0.1`, `192.168.1.1`, `100.64.1.1`, `127.0.0.1`, `169.254.169.254` → denied.
5. IPv4 multicast `224.0.0.0/4`: `224.0.0.1`, `232.0.0.1`, `239.255.255.254` → denied (companion report covers boundaries).
6. Limited broadcast `255.255.255.255` → denied.
7. Benchmarking/documentation: `198.18.0.1`, `192.0.2.1`, `198.51.100.1`, `203.0.113.1` → denied.
8. Boundary pairs around every committed range (e.g. `9.255.255.255` eligible-side vs `10.0.0.0` denied; `192.167.255.255` vs `192.168.0.0`) → correct side each time.
9. **Eligible unicast ending in `.255`:** an address in an ALLOCATED /8, outside all deny blocks, last octet 255 → **eligible** (the removed blanket rule must not resurface).
10. IPv4-mapped with eligible IPv4 (`::ffff:8.8.8.8`) → denied (P4 form rule; embedded address also checked).
11. IPv4-mapped with prohibited IPv4 (`::ffff:127.0.0.1`, `::ffff:169.254.169.254`, `::ffff:224.0.0.1`) → denied.
12. IPv4-compatible (`::1.2.3.4`) → denied.
13. IPv6 global unicast eligible: representative `2001:4860:4860::8888`-class, `2606:4700::1111`-class → eligible (subject to P3).
14. IPv6 special-purpose: `2001:db8::1`, `2001:2::1`, `3fff::1`, `5f00::1`, `100::1`, anycast `2001:1::1` → denied.
15. IPv6 ULA/loopback/link-local/multicast/unspecified/documentation: `fc00::1`, `::1`, `fe80::1`, `ff02::1`, `::`, `2001:db8::1` → denied.
16. Transition/translation: `64:ff9b::1`, `2002:7f00:0001`, Teredo `2001:0000:4136:e37d:8000:63bf:399b`-form → denied.
17. Zone identifiers: `fe80::1%eth0` → denied.
18. Malformed: `999.1.1.1`, `2001:db8:::1`, empty, non-address strings → denied (`malformed`).
19. Unknown/unallocated IPv4 /8 absent from snapshot → denied (fail-closed on unclassified).
20. Mixed DNS (one eligible + one denied answer) → whole destination denied.
21. DNS rebinding fixture (eligible at resolution, denied-at-connect) → connect only to validated IP (harness peer assertion).
22. Redirects to denied classes (loopback, private, link-local, metadata, ULA, multicast, mapped forms) → `RedirectBlocked` each.
23. Provider-authorized hostname resolving to denied addresses → denied by P2/P3 (check B does not override).
24. Unapproved public hostname → `DestinationNotAuthorized` (check B), no DNS performed.
25. Policy version mismatch (app built against v3, snapshot v4 in CI) → CI failure.
26. New registry entry absent from shipped snapshot → documents current behaviour (passes against stale table) **and** asserts the CI diff gate catches it (build-time).
27. **Multicast from an approved provider hostname** (e.g. an allowlisted host whose DNS answers `224.0.0.x`/`232.x`) → denied by P2/P3 regardless of check B.
28. Deliberately stale policy snapshot: classification decisions recomputed against a stale table differ from current registry → CI drift test detects (build-time).
29. Prefix-overlap precedence: an address in both an eligible /8 and a deny override (e.g. `100.64.1.1` — allocated-ish space vs CGNAT deny) → deny wins; diagnostic names the deny block.
30. Generator reproducibility: regenerate the policy from the exact committed inputs → byte-identical output asserted.

## 8. Unverified items (explicit)

1. The committed snapshots are point-in-time; live registries may already differ (CI gate G-B1 closes this at build time, not now).
2. Per-/8 ALLOCATED status does not guarantee every address inside is individually assigned or reachable; eligibility is an allocation-status test, deliberately bounded in its claim.
3. Directed-broadcast residual risk (§4) is accepted and bounded, not solved.
4. No Rust/library helper has been vetted (G-B2); the policy is registry-table-driven by design.
5. Nothing implemented, tested, or runtime-verified.

## 9. Supersession map (clause level)

- **Replaces:** M0.5.3 SSRF report §2 E4 (residual "eligible only in combination with check B" allowance) → replaced by P2 positive allocation qualification; policy id v2 → **v3**; M0.5.3 §5's directed-broadcast "denied by rule" row → removed (companion report).
- **Retains unchanged:** M0.5.3 §1 three-check model; §3 registry-property semantics and the Globally-Reachable-is-not-safe finding; §6 DNS/connection procedure (pinning, no pooling, no proxy env, no Happy Eyeballs, 5-hop redirect cap, https-only upgrades); §7 provider destination policy (evidence-driven, no speculative hosts); M0.5.2 report 2 error hygiene.
- **Companion:** multicast restoration and `.255` removal are specified in `Lythora_M0.5.4_IP_Range_and_Broadcast_Corrections.md` and are part of this policy's P2/P3 committed tables.