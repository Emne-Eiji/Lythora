# Lythora M0.5.5 — IPv6 Allocation Eligibility Correction

**Date:** 2026-12-24 · **Operator:** Saffron (Perch) · **Supersedes:** `report/M0.5.4/Lythora_M0.5.4_Positive_IP_Destination_Eligibility_Policy.md` §3 P2's IPv6 rule ("the address must lie within 2000::/3") and the corresponding policy-table input. M0.5.4 preserved unmodified. Documentation-only; not implemented, not tested.

This document is complete and independently readable. IPv4 handling is unchanged except as reconciled in `Lythora_M0.5.5_IPv4_Registry_Count_and_Multicast_Source_Reconciliation.md`.

---

## 1. The defect being corrected

M0.5.4's IPv6 positive rule accepted **any** address inside `2000::/3` (the Global Unicast envelope, RFC 3513/4291), relying on later deny rows to catch the exceptions. That is too broad, and the registry itself says so. The IANA IPv6 Global Unicast Address Assignments registry (re-fetched 2026-12-24; **Last Updated 2025-10-10**) states in its own Note:

> "The assignable Global Unicast Address space is defined in [RFC 3513] as the address block 2000::/3 … **All address space in this block not listed in the table below is reserved by IANA for future allocation.**"

So an address can be inside `2000::/3`, absent from the allocation table, match no special-purpose deny row, and still be **unallocated and reserved for future use**. M0.5.4's claim that unallocated IPv6 space fails closed did not hold for that space. M0.5.5 replaces envelope acceptance with **positive membership in the listed allocation set**.

## 2. Authoritative source (re-fetched this milestone)

- **Registry:** IANA IPv6 Global Unicast Address Assignments — https://www.iana.org/assignments/ipv6-unicast-address-assignments (page title: "IPv6 Global Unicast Address Space"; reference RFC 7249).
- **Retrieved:** 2026-12-24. **Registry Last Updated:** 2025-10-10.
- **Format fetched:** TXT (`…/ipv6-unicast-address-assignments.txt`), 11,862 bytes.
- **SHA-256 of the fetched snapshot:** `D576AA1717E94FA81BE5109220B708895522D973D49A9F1BFB0EB81519FF67E2`.
- **Registration procedure (verbatim from the registry):** allocations to RIRs follow the ICANN global addressing policy; all other assignments require IETF Review.
- Supporting sources: IANA IPv6 Address Space registry (https://www.iana.org/assignments/ipv6-address-space , Last Updated 2025-10-23); IANA IPv6 Special-Purpose Address Registry (https://www.iana.org/assignments/iana-ipv6-special-registry , Last Updated 2025-10-09); RFC 4291 (current IPv6 addressing architecture); RFC 3513 — **historical, obsoleted by RFC 4291** (cited only for the envelope definition the registry itself references); RFC 9812 (current IANA registry guidance; consulted for registry semantics); RFC 6890.

**Registry content verified from the fetched snapshot (2026-12-24):** 54 prefix rows. 45 rows carry status ALLOCATED; the remaining rows are RESERVED or carry transition notes (`2002::/16` 6to4 — "See [IPv6 Special-Purpose Address Space] for details"; `3ffe::/16` — RESERVED, deprecated; `3fff::/20` — RESERVED, Documentation; `2001::/23` — see §3). Rows include ordinary RIR allocations such as `2001:200::/23` (APNIC, ALLOCATED), `2400::/12` (APNIC), `2600::/12` (ARIN), `2800::/12` (LACNIC), `2a00::/12` (RIPE NCC), `2c00::/12` (LACNIC), and progressively finer IANA-reserved subdivisions at the top of `2000::/3` (`2d00::/8`, `2e00::/7`, `3000::/5`, … `3ffc::/15` — all RESERVED), plus `3ffe::/16` and `3fff::/20` (RESERVED).

## 3. The corrected positive eligibility rule (IPv6)

**IPv6 eligibility = positive membership in the committed eligible-prefix set**, constructed deterministically from the registry:

### 3.1 Construction procedure (deterministic)

1. **Input:** the committed snapshot of the IPv6 Global Unicast Address Assignments registry (§2 identity: URL + Last Updated + SHA-256), plus the IPv6 Special-Purpose registry snapshot and the IPv6 Address Space snapshot as deny inputs.
2. **Parse rows strictly:** prefix (canonical CIDR), registration authority, date, status, note. Rows that fail strict parsing fail the build (generator assertion, §5).
3. **Eligible-candidate rows:** status **ALLOCATED** with no disqualifying note. (The snapshot uses ALLOCATED and RESERVED; LEGACY does not appear in this registry. Any unknown status value fails the build.)
4. **Disqualifying notes** (each removes the row from eligibility, wholly or partially):
   - **"This range has been partially allocated. See [IPv6 Special-Purpose Address Space] for details."** — applies to `2001::/23` (IANA, ALLOCATED, 1999-07-01). The row's own note directs the reader to the special-purpose registry, where the sub-allocations inside `2001::/23` are enumerated (TEREDO `2001::/32`, PCP/TURN/DNS-SD anycasts `2001:1::/…`, benchmarking `2001:2::/48`, AMT `2001:3::/32`, AS112-v6 `2001:4:112::/48`, deprecated ORCHID `2001:10::/28`, and the RIR /23-or-smaller allocations `2001:200::/23` … `2001:1c00::/22` listed as their own rows). **Handling:** `2001::/23` is **not** accepted as a covering prefix. Eligibility inside it is established **only** by its own explicit rows (the RIR /22–/23 allocations listed separately in the table, e.g. `2001:200::/23`, `2001:400::/23`, `2001:600::/23`, `2001:800::/22`, `2001:c00::/23`, `2001:e00::/23`, `2001:1200::/23`, `2001:1400::/22`, `2001:1800::/23`, `2001:1a00::/23`, `2001:1c00::/22`) minus every special-purpose subrange deny row. **Unlisted portions of `2001::/23` (including the whole `2001:0::/…` region between the listed allocations) are denied.** No sub-allocation is invented or inferred from routing observations.
   - **Transition-mechanism notes** — `2002::/16` (6to4) is ALLOCATED but its note points to the special-purpose registry; it is **denied** by the retained transition-form rule (§3.2 T-list) regardless.
5. **Exclusions applied after candidate selection (deny overrides, always win):**
   - Every row of the IPv6 Special-Purpose registry (all entries deny regardless of column values — M0.5.3/M0.5.4 finding retained: several are Globally Reachable = True).
   - Transition/translation forms: IPv4-mapped `::ffff:0:0/96`, IPv4-compatible `::/96`, 6to4 `2002::/16`, Teredo `2001::/32`, NAT64 `64:ff9b::/96` and `64:ff9b:1::/48`, ORCHID forms `2001:10::/28` / `2001:20::/28`.
   - Zone identifiers: any address text carrying `%zone` → malformed/denied.
6. **Normalization:** every prefix canonicalized (network address + length; IPv6 compressed form per RFC 5952); membership testing is exact CIDR containment, never substring or heuristic matching.
7. **Overlap precedence:** deny overrides win over any eligible prefix, including more-specific eligible prefixes; eligible prefixes never override a deny; **unlisted gaps between two eligible prefixes remain denied** (membership is per-listed-prefix, not interval-covering).
8. **Unknown/unlisted/unallocated → deny.** No residual allow path: the rule is "inside a positively listed eligible prefix and outside all deny overrides", full stop.

### 3.2 Final IPv6 algorithm (ordered)

```
A. Parse the address literal strictly (RFC 4291 syntax; reject zones, malformed text).
B. Deny transition/embedded forms: ::ffff:0:0/96, ::/96, 2002::/16, 2001::/32,
   64:ff9b::/96, 64:ff9b:1::/48, 2001:10::/28, 2001:20::/28.
C. Require exact membership in the committed eligible-prefix set (§3.1):
   listed ALLOCATED rows, with 2001::/23 handled per §3.1.4 only through its
   explicit sub-allocations minus deny subranges.
D. Deny any address inside an IPv6 Special-Purpose registry block.
E. Address eligible only if A–D all pass; otherwise typed AddressDenied{reason}.
```

Checks A (resolver provenance) and B (provider destination authorization) of the three-check model are **unchanged and independent**; address eligibility never substitutes for them and vice versa (M0.5.4 retained).

## 4. What changed vs M0.5.4 (and what did not)

| Aspect | M0.5.4 (v3) | M0.5.5 (v4) |
|---|---|---|
| IPv6 positive rule | inside `2000::/3` envelope | **positive membership in listed ALLOCATED prefixes**, with partial-allocation handling |
| Unlisted IPv6 space inside envelope | passed P2 (defect) | **denied** (registry note: reserved for future allocation) |
| `2001::/23` | covered by envelope | covering prefix **rejected**; only explicit sub-allocations eligible, minus special-purpose subranges |
| Special-purpose denies | retained | retained unchanged (plus registry-as-input) |
| Transition forms | denied | denied unchanged |
| IPv4 rule | ALLOCATED/LEGACY /8 membership | **unchanged** (counts reconciled separately) |
| Three-check model, DNS pinning, redirects, provider policy | retained | retained unchanged |

## 5. Generator assertions (specified; generator does not yet exist — implementation gate)

1. Every row of the committed unicast-assignments snapshot parses (prefix, authority, date, status, note); parse failures fail the build.
2. Eligible set contains only ALLOCATED rows; RESERVED/unknown statuses are excluded and any unknown status fails the build.
3. `2001::/23` never appears in the eligible set as a covering prefix; its eligible contribution is exactly the intersection of its explicitly listed sub-allocations with the complement of all deny rows.
4. `2002::/16`, `3ffe::/16`, `3fff::/20` never appear in the eligible set.
5. Deny overrides (special-purpose + transition list) are applied after eligibility; no eligible prefix may contain a deny block without the deny winning at classification time.
6. Input snapshot identities (URL, Last Updated, SHA-256) are recorded in the generated policy metadata.
7. Identical inputs produce byte-identical output (reproducibility test).
8. **Status honesty:** no generator script or committed snapshot artifact exists in the repository today; M0.5.4's wording that they are "committed" is withdrawn (see the IPv4/multicast reconciliation report §5). The generator, its snapshots, and its CI integration are **future implementation gates**, specified here, not present artifacts.

## 6. Test specifications (20 groups; specifications only — none run)

1. Address inside a positively listed ordinary allocation (e.g. a `2400::/12`-region address, `2620::/23`-region) → eligible subject to all other checks.
2. Address inside `2000::/3` but **not** in any listed prefix (e.g. an address in a gap between listed rows, or inside `2d00::/8`) → **denied** (the M0.5.4 defect case).
3. Address inside `2001::/23` but outside every explicitly listed sub-allocation and outside any deny subrange (e.g. `2001:40::…`-class addresses not covered by a listed row) → **denied** (partial-allocation handling).
4. Address inside a documented partial allocation that **is** a listed sub-allocation (e.g. `2001:400:…` within `2001:400::/23`, ARIN) and outside deny subranges → eligible.
5. Every committed IPv6 special-purpose deny row → denied (loopback `::1`, unspecified `::`, link-local `fe80::/10`, ULA `fc00::/7`, multicast `ff00::/8`, documentation `2001:db8::/32`, benchmarking `2001:2::/48`, discard `100::/64`, dummy `100:0:0:1::/64`, `3fff::/20`, `5f00::/16`, `2001:30::/28`, anycasts `2001:1::…`).
6. NAT64 `64:ff9b::/96`, 6to4 `2002:7f00:0001`, Teredo form, IPv4-mapped `::ffff:2400::1`, IPv4-compatible `::2400:1`, ORCHID → denied (transition rule B).
7. Zone identifiers `fe80::1%eth0`, `2001:400::1%1` → denied (strict parse).
8. Malformed IPv6 text (`2001:db8:::1`, `2001:db8::1::2`, empty) → denied.
9. Boundary: first and last address of each committed eligible prefix → eligible-side; the address immediately below and above each → evaluated independently (gap addresses denied).
10. Boundary: immediately below/above each deny override → correct side.
11. Overlap: an address inside both an eligible prefix and a deny row (e.g. inside `2001:200::/23` and inside a special-purpose subrange if any overlapped) → **deny wins**.
12. Unlisted gap between two valid positive prefixes → denied (membership semantics, not interval covering).
13. Mixed AAAA answers (one eligible + one denied) → whole destination denied (retained rule).
14. Provider-authorized hostname resolving to an unlisted IPv6 address → denied by eligibility (check B does not override).
15. Policy version mismatch (app on v4, registry snapshot newer in CI) → CI failure.
16. Generator determinism: identical inputs → byte-identical output.
17. A newly listed IANA allocation must not become eligible in a released application until its reviewed policy version ships (stale-table behaviour documented; CI catches at build time).
18. Registry row marked partially allocated (`2001::/23`) must not result in blanket acceptance of its covering prefix (assert eligible set excludes `2001::/23`).
19. Stale allocation snapshot identified by the drift check (build-time).
20. IPv4-mapped IPv6 containing an eligible IPv4 (`::ffff:8.8.8.8`) → denied by transition rule (form denial independent of embedded eligibility).

## 7. Limitations and unverified items

1. The committed snapshot is point-in-time (2025-10-10); live registry may differ — CI drift gate is the control, not a present guarantee.
2. Listed ALLOCATED prefixes establish IANA-level allocation, not per-address assignment or reachability; eligibility is an allocation-status test with a deliberately bounded claim (M0.5.4 §8.2 retained).
3. The `2001::/23` sub-allocation mapping depends on the snapshot's own row structure; if IANA restructures the table, the generator's partial-allocation handling must be re-reviewed (build-time assertion 3 guards regressions).
4. RFC 9812 was consulted for registry semantics; no claim rests on unverified content beyond what the fetched registry pages state.
5. Nothing implemented, tested, or runtime-verified.