# Lythora M0.5.6 — IPv6 Prefix Containment and Test Corrections

**Date:** 2026-12-25 · **Operator:** Saffron (Perch) · **Supersedes:** `report/M0.5.5/Lythora_M0.5.5_IPv6_Allocation_Eligibility_Correction.md` §3.1 item 4 (the partial-allocation handling of `2001::/23`), §3.1 construction steps referencing "explicitly listed sub-allocations", §5 generator assertion 3, and the malformed test vector in §6 test 6. M0.5.5 preserved unmodified. Documentation-only; no tests run.

This document is complete and independently readable.

---

## 1. The defect being corrected

M0.5.5 §3.1.4 described the registry rows `2001:200::/23`, `2001:400::/23`, `2001:600::/23`, `2001:800::/22`, `2001:c00::/23`, `2001:e00::/23`, `2001:1200::/23`, `2001:1400::/22`, `2001:1800::/23`, `2001:1a00::/23`, `2001:1c00::/22` as sub-allocations **inside** the partially allocated parent `2001::/23`, and built the eligibility rule for that parent on that (incorrect) containment. The containment relationship is false. M0.5.6 recomputes it with exact numeric CIDR arithmetic.

## 2. Source re-verification (retrieved 2026-12-25)

- **Registry:** IANA IPv6 Global Unicast Address Assignments — https://www.iana.org/assignments/ipv6-unicast-address-assignments
- **Format:** TXT (`…/ipv6-unicast-address-assignments.txt`), **11,862 bytes**.
- **Retrieved:** 2026-12-25. **Registry Last Updated:** 2025-10-10 (unchanged).
- **SHA-256:** `D576AA1717E94FA81BE5109220B708895522D973D49A9F1BFB0EB81519FF67E2` — **byte-identical to the M0.5.5 snapshot** (retrieved 2026-12-24). No drift; no snapshot mixing; the M0.5.5 analysis inputs remain valid except for the containment error corrected here.
- Supporting: IANA IPv6 Special-Purpose Address Registry (https://www.iana.org/assignments/iana-ipv6-special-registry , Last Updated 2025-10-09); IANA IPv6 Address Space (https://www.iana.org/assignments/ipv6-address-space , 2025-10-23); RFC 4291 (current); RFC 3513 (**historical, obsoleted by RFC 4291**); RFC 5952 (canonical text representation); RFC 6890/9812 (registry semantics).

## 3. Exact CIDR containment arithmetic (numeric, not textual)

Method: every prefix was expanded to its full 8-hextet form and compared by numeric bit containment (top-/23-bits equality on the 128-bit network number). No string-prefix matching was used.

### 3.1 The parent `2001::/23`

- Second hextet of `2001::` = **0x0000**; a /23 fixes the top 7 bits of the second hextet.
- **Range: `2001::` through `2001:1ff:ffff:ffff:ffff:ffff:ffff:ffff`** — second hextets **0x0000 through 0x01ff**.

### 3.2 Every prefix M0.5.5 cited as a "sub-allocation" — actual containment

| Prefix | Second hextet | vs `2001::/23` (top-7-bits fixed value) | Result |
|---|---|---|---|
| `2001:200::/23` | 0x0200 | 0x0200 ≠ 0x0000 | **DISJOINT — outside** |
| `2001:400::/23` | 0x0400 | 0x0400 ≠ 0x0000 | **DISJOINT — outside** |
| `2001:600::/23` | 0x0600 | 0x0600 ≠ 0x0000 | **DISJOINT — outside** |
| `2001:800::/22` | 0x0800 | 0x0800 ≠ 0x0000 | **DISJOINT — outside** |
| `2001:c00::/23` | 0x0c00 | 0x0c00 ≠ 0x0000 | **DISJOINT — outside** |
| `2001:e00::/23` | 0x0e00 | 0x0e00 ≠ 0x0000 | **DISJOINT — outside** |
| `2001:1200::/23` | 0x1200 | 0x1200 ≠ 0x0000 | **DISJOINT — outside** |
| `2001:1400::/22` | 0x1400 | 0x1400 ≠ 0x0000 | **DISJOINT — outside** |
| `2001:1800::/23` | 0x1800 | 0x1800 ≠ 0x0000 | **DISJOINT — outside** |
| `2001:1a00::/23` | 0x1a00 | 0x1a00 ≠ 0x0000 | **DISJOINT — outside** |
| `2001:1c00::/22` | 0x1c00 | 0x1c00 ≠ 0x0000 | **DISJOINT — outside** |

**All eleven are disjoint from `2001::/23`.** None begins inside the parent's 0x0000–0x01ff second-hextet window. M0.5.5's claim that they are allocations "inside" the parent is withdrawn.

### 3.3 Full snapshot scan for genuinely contained rows

The complete fetched snapshot (54 prefix rows) was scanned for any row, other than the parent itself, whose network falls within `2001::/23`. **Result: none.** No registry row in the IPv6 Global Unicast Address Assignments registry is mathematically contained within `2001::/23`. The row immediately following the parent in the table (`2001:200::/23`, APNIC) is the first *neighbouring* allocation and lies outside it.

### 3.4 What actually lives inside `2001::/23`

The space inside the parent is accounted for by the **IPv6 Special-Purpose Address Registry**, whose entries falling inside the 0x0000–0x01ff window (verified by containment arithmetic) are:

| Special-purpose entry | Registry name | Inside `2001::/23`? |
|---|---|---|
| `2001::/32` | IETF Protocol Assignments (incl. TEREDO `2001::/32`) | Yes |
| `2001:1::1/128`, `2001:1::2/128`, `2001:1::3/128` | PCP / TURN / DNS-SD Anycast | Yes |
| `2001:2::/48` | Benchmarking (RFC 5180) | Yes |
| `2001:3::/32` | AMT (RFC 7450) | Yes |
| `2001:4:112::/48` | AS112-v6 (RFC 7535) | Yes |
| `2001:10::/28` | Deprecated ORCHID (RFC 4843) | Yes |
| `2001:20::/28` | ORCHIDv2 (RFC 7343) | Yes |
| `2001:30::/28` | Drone Remote ID DETs (RFC 9374) | Yes |

(`2001:db8::/32` Documentation and the remaining special-purpose rows lie outside this window and are unaffected by this analysis.)

### 3.5 Final eligibility conclusion for `2001::/23`

1. The IANA row `2001::/23` is ALLOCATED but carries the partial-allocation note ("This range has been partially allocated. See [IPv6 Special-Purpose Address Space] for details.").
2. The covering prefix is **not admitted wholesale** (M0.5.5 rule retained).
3. **No genuinely contained, positively eligible registry allocation exists inside it** (§3.3): the registry lists no more-specific row within the parent.
4. The portions of the parent occupied by special-purpose entries (§3.4) are **denied by the deny overrides** (retained rule: every special-purpose entry denies regardless of column values).
5. The remaining portions of the parent are **unlisted in the positive allocation set** and therefore **denied** (registry note: unlisted space in the envelope is reserved by IANA; no implied covering prefix).
6. **Conclusion: the entire `2001::/23` range is denied** under the combined positive-allocation and deny-override rules. No address inside `2001::/23` is eligible.

This is a *stronger and cleaner* result than M0.5.5's: M0.5.5's rule accidentally produced the same denial for the parent but justified it with a fictitious sub-allocation structure. The corrected justification is: no contained positive allocations exist; everything inside is either special-purpose (denied) or unlisted (denied).

### 3.6 The eleven disjoint prefixes: corrected treatment

Each of the eleven prefixes (§3.2) is a **separate, independently listed ALLOCATED row** in the registry (APNIC/ARIN/RIPE NCC/LACNIC allocations, dated 1999–2004 per the snapshot). Under the corrected policy they are assessed by the **ordinary positive-membership rule for their exact prefix**, followed by all special-purpose and transition-form denials — exactly like `2400::/12` or `2620::/23`. M0.5.5's error did not change their final eligibility (they were eligible either way, since M0.5.5 only re-routed them through the parent's partial-allocation machinery), but the *reasoning* and the generator rule were wrong and are corrected here. No prefix is excluded merely because M0.5.5 mis-described it.

## 4. Corrected partial-allocation generator rule (supersedes M0.5.5 §5 assertion 3)

**Old (withdrawn):** "2001::/23 never appears in the eligible set as a covering prefix; its eligible contribution is exactly the intersection of its explicitly listed sub-allocations with the complement of all deny rows."

**New rule:**

1. A partial-allocation parent is **never** admitted as a covering prefix, regardless of note wording.
2. Candidate more-specific rows are admitted as positive candidates **only if numeric CIDR containment in the parent is proven** (network-number arithmetic on the full 128-bit value; textual resemblance — including a shared "2001:" prefix — proves nothing).
3. No disjoint or adjacent prefix may be treated as a child of any parent.
4. Every candidate remains subject to all special-purpose and transition-form denials.
5. Unlisted gaps inside or outside any parent remain denied; membership is per-listed-prefix, never interval-covering.
6. Ambiguous parent/child relationships (a note whose structure cannot be mapped to exact registry rows) **fail closed and fail the build** for review; the generator must not guess.
7. For the current snapshot specifically: the rule yields the §3.5 result (entire `2001::/23` denied) because containment scanning finds zero contained rows. If a future snapshot lists genuinely contained rows, the rule evaluates them exactly as §3.6 evaluates the disjoint neighbours.

The generator does not exist yet; this is a specified future artifact (implementation gate), not a present one.

## 5. Test-vector audit of M0.5.5 §6

Every IPv6 literal in M0.5.5 §6 was audited for syntactic validity:

| M0.5.5 vector | Verdict |
|---|---|
| `::ffff:2400::1` (test 6) | **MALFORMED — two `::` compression markers.** Confirmed by parser: rejected as double-compression. It could never have exercised the mapped-address rule; it would have "passed" only as a malformed-input rejection, masking the intended test. **Removed/replaced.** |
| `::ffff:127.0.0.1`, `::ffff:169.254.169.254`, `::ffff:224.0.0.1`, `::ffff:239.255.255.254` (tests 11, B8) | Valid mapped syntax. Retained. |
| `::1.2.3.4` (test 12, IPv4-compatible) | Valid IPv4-compatible syntax. Retained. |
| `2001:db8:::1`, `2001:db8::1::2` (test 8) | Malformed by design (triple colon / double compression). Retained as malformed tests. |
| `64:ff9b::1`, `2002:7f00:0001`, Teredo form, zone forms | Valid syntax for their intended classes. Retained. |
| `fe80::1%eth0` (test 7) | Valid address + zone identifier; denied for the zone rule. Retained. |

**Corrected mapped-address vectors** (each must **parse successfully first**, then be denied for the mapped-form policy reason — a parser rejection would be the wrong pass):

- `::ffff:8.8.8.8` — valid mapped form; embedded IPv4 (8.8.8.8) is otherwise in eligible allocated space; **denied solely because mapped forms are prohibited**. This is the vector that replaces `::ffff:2400::1`.
- `::ffff:127.0.0.1` — valid mapped form; embedded IPv4 prohibited independently; denied for the mapped-form rule (and would be denied regardless).
- `::ffff:224.0.0.1` — valid mapped form embedding multicast; denied for the mapped-form rule (multicast denial is the embedded-address backstop).

Duplication check: M0.5.5 test 20 (mapped with eligible embedded IPv4) and the corrected test-6 replacement are the same behaviour; the suite keeps **one** eligible-embedded mapped test (`::ffff:8.8.8.8`) and keeps the prohibited-embedded and multicast-embedded mapped tests as distinct cases, so no test is redundant and each exercises a distinct intended behaviour.

## 6. Corrected IPv6 test specifications (18; specifications only — none run)

Each test states: exact input, parse expectation, containment fact, expected eligibility, typed denial reason, supporting source row/rule.

| # | Input / check | Parse | Containment fact | Expected | Reason / source |
|---|---|---|---|---|---|
| 1 | Containment calculation `2001::/23` | — | Range `2001::`–`2001:1ff:ffff:ffff:ffff:ffff:ffff:ffff`; 2nd hextets 0x0000–0x01ff | Arithmetic assertion | Numeric CIDR (§3.1) |
| 2 | First/last address of `2001::/23`: `2001::`, `2001:1ff:ffff:ffff:ffff:ffff:ffff:ffff` | Valid | Inside parent | **Denied** | §3.5: no contained positive allocation; unlisted/special-purpose only |
| 3 | Genuinely contained more-specific rows | — | **None exist** in the snapshot (§3.3) | Assertion: eligible set contains no row contained in `2001::/23` | Snapshot scan |
| 4 | Special-purpose entries inside parent (§3.4 list) | Valid | Inside `2001::/23` | **Denied** | Special-purpose deny overrides |
| 5 | Any special-purpose subrange inside parent | Valid | Inside | **Denied** (regression: deny precedence) | Deny-overrides rule |
| 6 | Unlisted gap inside parent (e.g. `2001:40::1`, not in any listed row) | Valid | Inside parent, unlisted | **Denied** | Unlisted-space denial (§3.5.5) |
| 7 | `2001:200::/23` address (e.g. `2001:200::1`) | Valid | **Disjoint** from parent (2nd hextet 0x0200) | **Eligible** (ordinary listed ALLOCATED row, APNIC 1999-07-01), subject to all denials and checks A/B | §3.6; snapshot row |
| 8 | `2001:400::/23` address (e.g. `2001:400::1`) | Valid | **Disjoint** from parent (0x0400) | **Eligible** (ARIN 1999-07-01 row) | §3.6; snapshot row |
| 9 | Other cited prefixes sampled (`2001:800::/22` e.g. `2001:800::1`; `2001:1c00::/22` e.g. `2001:1c00::1`) | Valid | Disjoint | **Eligible** per their own rows | §3.6 |
| 10 | Boundary below/above parent: `2001:1ff:ffff:ffff:ffff:ffff:ffff:ffff` (last inside) and `2001:200::` (first outside) | Valid | Last inside → denied per #2; first outside → eligible per #7 | Correct sides | §3.1/§3.2 |
| 11 | `::ffff:8.8.8.8` | **Parses successfully** | Mapped form | **Denied** | Mapped-form transition rule (embedded IPv4 otherwise eligible) |
| 12 | `::ffff:127.0.0.1` | Parses | Mapped form | **Denied** | Mapped-form rule (embedded prohibited independently) |
| 13 | `::1.2.3.4` (IPv4-compatible) | Parses | `::/96` form | **Denied** | IPv4-compatible transition rule |
| 14 | `::ffff:2400::1` (the removed vector) and `2001:db8:::1` | **Rejected as malformed** | — | Denied as malformed, **separately from** mapped-form tests | Double-compression / triple-colon syntax |
| 15 | Boundary pairs around `2001:200::/23` and `2001:400::/23` (first/last inside; immediately below/above) | Valid | Per their own rows | Eligible inside; outside evaluated by their own membership | Listed-row membership semantics |
| 16 | Address inside both an eligible prefix and a deny row (construct from snapshot, e.g. any ORCHIDv2 `2001:20::/28` address vs ORCHID transition rule) | Valid | Overlap | **Deny wins** | Deny precedence |
| 17 | Unlisted gap between two positive prefixes (e.g. between `2001:200::/23` end and `2001:400::/23` start) | Valid | Not in any listed row | **Denied** | Per-prefix membership, not interval covering |
| 18 | Mixed AAAA answer (one eligible + one denied address) for a provider-authorized host | — | — | **Whole destination denied** | Mixed-answer fail-closed rule (retained) |

## 7. Limitations and unverified items

1. Snapshot is point-in-time (2025-10-10; re-fetched identical 2026-12-25); CI drift gate remains the future control.
2. Listed ALLOCATED status establishes IANA-level allocation, not per-address assignment or reachability (bounded claim retained from M0.5.4/M0.5.5).
3. The containment analysis used a hextet-level parser for this milestone's arithmetic; the future implementation's CIDR parser must be independently tested (the malformed-vector discipline in §5–§6 is the specification for that).
4. Nothing implemented, tested, or runtime-verified; all tests are specifications.

## 8. References (retrieved 2026-12-25 unless noted)

- IANA IPv6 Global Unicast Address Assignments (TXT, 11,862 bytes, SHA-256 `D576AA17…`, Last Updated 2025-10-10): https://www.iana.org/assignments/ipv6-unicast-address-assignments
- IANA IPv6 Special-Purpose Address Registry (Last Updated 2025-10-09): https://www.iana.org/assignments/iana-ipv6-special-registry
- IANA IPv6 Address Space (2025-10-23): https://www.iana.org/assignments/ipv6-address-space
- RFC 4291; RFC 3513 (historical/obsoleted); RFC 5952; RFC 6890; RFC 9812: https://datatracker.ietf.org/doc/html/rfc4291 (+ peers)