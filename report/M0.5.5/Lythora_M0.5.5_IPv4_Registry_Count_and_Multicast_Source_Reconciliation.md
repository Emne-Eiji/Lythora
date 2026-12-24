# Lythora M0.5.5 — IPv4 Registry Count and Multicast Source Reconciliation

**Date:** 2026-12-24 · **Operator:** Saffron (Perch) · **Supersedes:** the IPv4 count figures in `report/M0.5.4/Lythora_M0.5.4_Positive_IP_Destination_Eligibility_Policy.md` §2 (the "226 lines carry ALLOCATED or LEGACY, 60 carry RESERVED" observation) and the "committed" generator/snapshot wording in M0.5.4 §5. Adds the IANA IPv4 Multicast Address Space registry as a direct policy source. M0.5.4 preserved unmodified. Documentation-only; counting performed by scripted parse of the fetched snapshot (analysis only — no generator artifact is created or committed).

This document is complete and independently readable.

---

## 1. The defects being corrected

1. **Unreconcilable counts.** M0.5.4 reported "226 ALLOCATED/LEGACY lines" and "60 RESERVED lines" — 286 total, impossible for a 256-entry /8 partition. The figures were grep artefacts (footnote continuation lines and wrapped rows counted as data). Recomputed below from the actual snapshot.
2. **Multicast source.** M0.5.4 derived multicast denial from the IPv4 Address Space registry's RESERVED rows only. The dedicated IANA IPv4 Multicast Address Space registry is added as a **direct** policy input.
3. **"Committed" overstatement.** M0.5.4 described generator scripts and machine-readable snapshots as "committed"; the M0.5.4 publication contained exactly seven Markdown reports and no source/configuration. Wording withdrawn (§5).

## 2. Source identity (re-fetched 2026-12-24)

| Item | Value |
|---|---|
| Registry | IANA IPv4 Address Space — https://www.iana.org/assignments/ipv4-address-space |
| Format fetched | TXT (`ipv4-address-space.txt`) |
| Retrieved | 2026-12-24 |
| Registry Last Updated | **2025-10-10** |
| Snapshot size | 44,502 bytes |
| **SHA-256 of fetched snapshot** | `977F6E20E6FD0F82728C1986BC6E37E5B64F98757722B78615BD99EE717BAA36` |
| Parser method (this reconciliation) | Line-anchored regex on `^0*(\d{1,3})/8\s`; first occurrence per /8 wins (wrapped continuation lines carry the RDAP URL, not a status, and are ignored); status read from the same line (`\bALLOCATED\b` / `\bLEGACY\b` / `\bRESERVED\b`); duplicate-prefix and missing-prefix detection over the parsed set |

## 3. Reproducible count (verified against the snapshot)

| Measure | Value |
|---|---|
| Distinct /8 prefixes represented | **256** (0/8 through 255/8; none missing; none duplicated) |
| ALLOCATED | **129** |
| LEGACY | **92** |
| **ALLOCATED + LEGACY (positive-eligibility set)** | **221** |
| RESERVED | **35** |
| UNALLOCATED | 0 (the snapshot uses no UNALLOCATED status; unallocated /8s such as 22/8's neighbours are carried as RESERVED or absent-by-design — see note) |
| Unknown/unexpected status | 0 |
| **Partition check** | 129 + 92 + 35 = **256** ✓ |

**Reconciliation notes (honest reporting):**

- The assignment's expected high-level partition (256 distinct /8; 221 ALLOCATED-or-LEGACY; 35 RESERVED) is **independently confirmed** by this parse: 129 + 92 = 221, plus 35 RESERVED = 256. No forced matching: the numbers emerged from the snapshot.
- **Zero-padding subtlety (why a naive count differs):** the snapshot zero-pads single-digit blocks (`022/8`, `026/8`, `029/8`, `030/8` — the four DISA LEGACY blocks). A parser keyed on unpadded digits misses these four and under-counts LEGACY by 4 (92 → 88) and the total (256 → 252). The contract parser must normalize leading zeros (§4 assertion 1).
- **Wrapped-line subtlety (why M0.5.4's 286 arose):** LEGACY rows wrap onto a second line carrying the RDAP URL; footnote markers (`[2][3]`, `[14]`) append to RESERVED rows. Counting raw matches of status words over-counts. The line-anchored, first-occurrence-per-prefix parse avoids both.
- Multicast /8s confirmed RESERVED in this snapshot: `224/8` through `239/8` (sixteen consecutive blocks), matching M0.5.4's structural claim.

## 4. Generator assertions (specified; generator is a future implementation gate — §5)

1. **Completeness:** every /8 from `0/8` through `255/8` is represented exactly once after leading-zero normalization (`022/8` ≡ `22/8`).
2. **No duplicates;** **no missing prefixes** (assert against the full 0–255 index).
3. **Recognized statuses only:** ALLOCATED, LEGACY, RESERVED (and UNALLOCATED if a future snapshot introduces it → treated as deny); any other status value **fails the build**.
4. **Totals identity:** status counts sum to the number of unique /8 rows (256 for this snapshot class).
5. **Eligibility rule:** only ALLOCATED and LEGACY enter the positive IPv4 set; RESERVED/UNALLOCATED fail closed.
6. **Deny precedence:** special-purpose and multicast denials override allocation eligibility unconditionally.
7. **Provenance recording:** input snapshot URL, Last Updated date, and SHA-256 recorded in generated policy metadata.
8. **Determinism:** identical snapshots produce byte-identical policy output.
9. **Multicast cross-check:** every /8 in `224/8`–`239/8` is RESERVED in the address-space snapshot **and** covered by the explicit `224.0.0.0/4` deny row; disagreement between the two sources fails the build (§6.3).

## 5. Withdrawal of "committed" wording (documentation correction)

M0.5.4 §5 stated the policy table is "generated from those [snapshots] at policy-build time … the generator and its inputs are committed". **Withdrawn.** Verified fact: the M0.5.4 publication commit (`a40589d`) added exactly seven Markdown reports; no generator script, policy table, or snapshot artifact exists in the repository. M0.5.5 likewise creates none (documentation-only milestone). Correct description going forward:

- The generator, committed input snapshots, and CI integration are **specified future artifacts** (implementation gates G-C3/G-B1, retained).
- M0.5.5's own counting was performed as **analysis** over a freshly fetched snapshot (reproducible by the method in §2); it does not add repository artifacts.
- When implemented, the generator's first committed action will be the snapshot files themselves, with their hashes recorded as in §2.

## 6. IPv4 Multicast Address Space registry as a direct source

### 6.1 Source identity (re-fetched 2026-12-24)

| Item | Value |
|---|---|
| Registry | IANA IPv4 Multicast Address Space — https://www.iana.org/assignments/multicast-addresses (formerly known as IPv4 Multicast Address Space Registry) |
| Format fetched | TXT (`multicast-addresses.txt`) |
| Retrieved | 2026-12-24 |
| Registry Last Updated | **2026-12-22** |
| Snapshot size | 140,741 bytes |
| **SHA-256 of fetched snapshot** | `64B62C2E1F32A3FA7F92C680C7F5BB9910A354AFA6C68A7F1F892798C3A292A7` |
| Content verified | Registry note confirms: "The multicast addresses are in the range 224.0.0.0 through 239.255.255.255. Address assignments are listed below." 583 data rows (prefix → assignment/authority); expert: Stig Venaas |

### 6.2 Policy treatment (unchanged denials, new direct input)

- **`224.0.0.0/4` remains explicitly denied**, now supported three ways: (1) structural exclusion — all sixteen `224/8`–`239/8` blocks are RESERVED in the address-space snapshot and never enter the positive set; (2) the explicit deny row; (3) **the multicast registry as a direct generator input**: the registry's stated range (224.0.0.0–239.255.255.255) is the authoritative definition of the deny row's extent.
- Denial holds even when the provider hostname is authorized (address check C independent of check B).
- Mapped IPv6 forms embedding multicast IPv4 (`::ffff:224.0.0.1`, `::ffff:239.255.255.254`) remain denied by the transition-form rule.
- IPv6 multicast (`ff00::/8`) denial unchanged.

### 6.3 Generator reconciliation of the two IPv4 sources

1. Address-space snapshot contributes the **positive set** (ALLOCATED/LEGACY /8s) and the RESERVED denials.
2. Multicast snapshot contributes the **authoritative multicast extent** (224.0.0.0–239.255.255.255 per its Note) and per-assignment detail (used for diagnostics, not for allowance — no multicast assignment may ever grant eligibility).
3. Explicit `224.0.0.0/4` deny row must exactly equal the union of RESERVED `224/8`–`239/8` rows; **any disagreement between the address-space statuses and the multicast range fails the build** (§4 assertion 9).
4. Special-purpose registry overlaps: deny precedence unambiguous — deny wins over eligibility always; most-specific prefix used only for diagnostic naming.

## 7. Test specifications (specifications only — none run)

Counting/generator:
1. Parse the §2 snapshot: assert 256 distinct /8s, no duplicates, no missing, leading-zero normalization (`022/8` counted).
2. Assert 129 ALLOCATED + 92 LEGACY + 35 RESERVED = 256; zero unknown statuses.
3. Assert eligible set = exactly the 221 ALLOCATED/LEGACY /8s; a known eligible address from each passes P2 (subject to deny rows).
4. Determinism: regenerate from identical inputs → byte-identical output.
5. Unknown-status injection → build failure.
6. Stale-snapshot injection → drift check detects (build-time).

Multicast:
7. First address `224.0.0.0` → denied; last address `239.255.255.255` → denied.
8. Representative addresses from multiple /8s within the range (`224.0.0.1`, `232.0.0.1`, `233.1.2.3`, `239.192.0.1`, `239.255.255.254`) → denied.
9. Boundaries: `223.255.255.255` (below; eligible-side if otherwise eligible) and `240.0.0.1` (above; RESERVED /4 denied) → correct sides.
10. Mapped IPv6 containing multicast (`::ffff:224.0.0.1`, `::ffff:239.255.255.254`) → denied.
11. Provider-authorized hostname resolving to a multicast address → denied by address check (check B does not override).
12. Generator consistency: address-space RESERVED rows for `224/8`–`239/8` agree with the multicast registry range; injected disagreement → build failure.
13. Explicit-deny preservation: removing the explicit `224.0.0.0/4` row from a candidate table → structural exclusion still denies (belt-and-braces assertion).
14. Snapshot change (registry Last Updated differs from committed) → CI drift failure.

## 8. Limitations and unverified items

1. Snapshot dates are point-in-time (2025-10-10 / 2026-12-22); live registries may differ; CI drift gate is the future control.
2. Per-/8 allocation status does not guarantee per-address assignment or reachability (bounded claim retained from M0.5.4).
3. The multicast registry's 583 assignment rows were verified for range/structure, not individually enumerated here; the generator will consume them fully at implementation time.
4. No generator exists; all assertions are specifications for the future implementation gate.