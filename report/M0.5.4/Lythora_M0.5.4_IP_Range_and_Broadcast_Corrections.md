# Lythora M0.5.4 — IP Range and Broadcast Corrections

**Date:** 2026-12-24 · **Operator:** Saffron (Perch) · Companion to `Lythora_M0.5.4_Positive_IP_Destination_Eligibility_Policy.md` (policy `lythora-ssrf-policy-v3`). Documents two specific corrections: restoration of IPv4 multicast denial and removal of the blanket IPv4 `.255` denial. M0.5.2/M0.5.3 preserved unmodified; exact superseded clauses listed in §6. Documentation-only; no tests run.

---

## 1. Correction 1 — Restore IPv4 multicast denial (`224.0.0.0/4`)

### 1.1 The defect

M0.5.2 explicitly denied `224.0.0.0/4` (Multicast, RFC 3171/5771 family). M0.5.3's consolidated IPv4 deny table (§5) **omitted it**: M0.5.3 relied on the IANA IPv4 *Special-Purpose* registry rows, but the special-purpose registry does not carry a single `224.0.0.0/4` row — multicast is designated in the **IPv4 Address Space Registry** as RESERVED per-/8 blocks `224/8` through `239/8`. A policy built only from special-purpose rows would therefore have silently lost multicast denial. This is exactly the class of omission the positive-eligibility policy exists to prevent, caught here explicitly.

### 1.2 Authoritative source and snapshot

- **IANA IPv4 Address Space Registry** — https://www.iana.org/assignments/ipv4-address-space/ipv4-address-space.xhtml ; machine-readable TXT/CSV/XML available from the same registry page. Registry "Last Updated": **2025-10-10** (as printed on the fetched snapshot, retrieved 2026-12-24).
- Verified from the fetched snapshot (2026-12-24): blocks `224/8`, `225/8`, … `239/8` (sixteen consecutive /8 blocks) each carry status **RESERVED** with designation **Multicast** (RFC reference [14] on the registry page; `234/8` and `239/8` carry additional notes [15]/[16] for specific sub-allocations, which do not change their RESERVED status).
- Supporting standards: RFC 5771 (IPv4 multicast address space) and RFC 4291/3513 for the IPv6 side (`ff00::/8`, already denied by M0.5.2/M0.5.3 and retained).

### 1.3 Policy-table representation

In `lythora-ssrf-policy-v3` the multicast denial is represented two ways, both committed:

1. **P2 positive rule:** /8 blocks `224/8`–`239/8` are RESERVED in the address-space snapshot, so they fail the positive allocation test automatically — no special code needed; the generated `eligible_v4_prefixes` set excludes them by construction.
2. **Explicit deny override (belt-and-braces):** the committed table additionally carries `224.0.0.0/4` as an explicit deny row (source: the sixteen RESERVED /8 rows above, aggregated; the aggregation is exact — the /4 equals the union of `224/8`–`239/8`). The explicit row exists so that a future snapshot change cannot accidentally make the space "eligible" by re-labeling; deny overrides win over eligibility (precedence rule, policy report §5).

### 1.4 Behaviour

Multicast destinations are **rejected even when the provider hostname is authorized** (check B does not override check C). Typed reason: `AddressDenied{multicast}`. IPv6 multicast (`ff00::/8`) remains denied (unchanged). IPv4-mapped IPv6 forms embedding multicast addresses (`::ffff:224.0.0.1`, `::ffff:239.255.255.254`) are denied by the P4 form rule and, independently, by the embedded-address check.

## 2. Correction 2 — Remove the blanket IPv4 `.255` denial

### 2.1 The defect

M0.5.3 §5 stated: "Directed broadcast (x.y.z.255) is denied by rule in addition (broadcast semantics; not a separately registered block for most networks)." That is **not a valid classification**. Whether an IPv4 address is a directed broadcast depends on the **network prefix and host bits** (RFC 919/922): `x.y.z.255` is a directed broadcast only for the subnet whose network is `x.y.z.0/24`-style — and the destination context available to Lythora (a resolved address with no remote subnet prefix) cannot establish that. A legitimate globally allocated unicast host can have a last octet of 255 (e.g. within an ALLOCATED /8, outside all deny blocks). Denying all `.255` addresses would reject valid destinations on a heuristic the registry data does not support.

### 2.2 Correct treatment (retained and removed parts)

- **Removed:** the blanket `x.y.z.255` denial rule.
- **Retained:** `255.255.255.255/32` (limited broadcast) — denied by P2 (RESERVED /32 in the address-space snapshot, designation "Limited Broadcast", RFC 8190/RFC 919 §7) and by P3. This is a properly registered classification, not a heuristic.
- **Retained:** all other properly classified reserved ranges (the P3 deny table).
- **Stated limitation (honest):** directed broadcasts inside allocated space are **not individually identifiable** from destination context (no remote subnet prefix is available). Residual risk is bounded: such an address would have to belong to a hostname that already passed check B's narrow allowlist, and no known media CDN resolves to subnet-broadcast addresses. Recorded as an accepted bounded residual risk — **not** solved, and not replaced by another heuristic.

### 2.3 IPv4-mapped IPv6 interaction

`::ffff:x.y.z.255` forms are denied by the P4 transition-form rule regardless of the embedded address (no legitimate media destination uses mapped forms). The embedded address is additionally checked against P2/P3 for the typed reason, but the form denial alone is sufficient.

## 3. Boundary and regression test specifications (specifications only — none run)

| # | Test | Input(s) | Expected | Authoritative reason |
|---|---|---|---|---|
| B1 | Multicast first address | `224.0.0.0` (and `224.0.0.1`) | Denied `AddressDenied{multicast}` | RESERVED /8 (address-space snapshot) |
| B2 | Multicast last address | `239.255.255.255` | Denied | RESERVED /8 `239/8` |
| B3 | Multicast mid-range | `232.0.0.1`, `233.1.2.3`, `239.192.0.1` | Denied | RESERVED /8s |
| B4 | Boundary below multicast | `223.255.255.255` | Evaluated by P2/P3 only (eligible if allocated and not deny-listed) | Not in `224/8`–`239/8` |
| B5 | Boundary above multicast | `240.0.0.1` | Denied | RESERVED /4 `240.0.0.0/4` |
| B6 | Eligible unicast ending `.255` | Representative address in an ALLOCATED /8, outside all deny blocks, last octet 255 (e.g. a committed-table example address) | **Not denied** for `.255` | Blanket rule removed; RFC 919/922 prefix dependence |
| B7 | Limited broadcast | `255.255.255.255` | Denied | RESERVED /32, Limited Broadcast |
| B8 | Mapped multicast | `::ffff:224.0.0.1`, `::ffff:239.255.255.254` | Denied | P4 form rule + embedded check |
| B9 | Mapped `.255` | `::ffff:8.8.8.255` (allocated-space example) | Denied by P4 form rule (embedded address itself would be eligible) | Form denial independent of embedded classification |
| B10 | Provider-authorized host → multicast | Allowlisted hostname whose DNS answers include `224.0.0.x`/`232.x` | Denied by check C regardless of check B | Multicast denial is address-class, not hostname-class |
| B11 | Regression: M0.5.2 multicast rows | Re-run M0.5.2 report 2 §5 test items touching `224.0.0.0/4` against v3 tables | All still denied | Non-regression assertion |
| B12 | Regression: no `.255` heuristic | Scan committed policy tables for any `*.255` pattern outside `255.255.255.255/32` and registered blocks | Zero occurrences | Prevents heuristic resurfacing |

## 4. Interaction with the positive policy (consistency)

- Multicast denial is now **structurally guaranteed** (P2 excludes RESERVED /8s) **and explicitly listed** (§1.3), so it survives snapshot changes in either direction.
- The `.255` removal changes **no other classification**: limited broadcast, all special-purpose rows, and all transition forms are untouched.
- Policy version: these corrections are part of `lythora-ssrf-policy-v3` (they ship together; no intermediate version).

## 5. Unverified items

1. Snapshot dates are point-in-time (address-space registry 2025-10-10; special-purpose 2026-12-08); CI drift detection (gate G-B1) is the maintenance control, not a present-day guarantee.
2. The directed-broadcast residual risk (§2.2) is accepted and bounded, not eliminated.
3. No tests run; B1–B12 are specifications.

## 6. Exact superseded clauses

| Historical document | Clause | Disposition |
|---|---|---|
| M0.5.2 SSRF report §2.1 IPv4 table | `224.0.0.0/4 Multicast — Deny` row | **Retained in substance** (restored into v3 via P2 + explicit deny row); M0.5.3's omission corrected |
| M0.5.3 SSRF report §5 IPv4 list | Absence of a multicast row | **Corrected** by this document + v3 tables |
| M0.5.3 SSRF report §5 | "Directed broadcast (x.y.z.255) is denied by rule" | **Removed**; replaced by §2.2 treatment (limited broadcast retained; limitation stated) |
| M0.5.3 SSRF report §8 tests | Any test relying on blanket `.255` denial | Superseded by B6/B12 here |