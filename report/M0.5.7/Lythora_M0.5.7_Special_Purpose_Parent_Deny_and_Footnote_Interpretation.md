# Lythora M0.5.7 — Special-Purpose Parent Deny and Footnote Interpretation

**Date:** 2026-12-25 · **Operator:** Saffron (Perch) · **Supersedes:** `report/M0.5.6/Lythora_M0.5.6_IPv6_Prefix_Containment_and_Test_Corrections.md` §3.4 (the enumeration of special-purpose entries inside `2001::/23`, which omitted the parent-level registry row) and extends the M0.5.6 §6 test suite with the parent-deny specifications in §6 below. M0.5.6 preserved unmodified. Documentation-only; no tests run; **no policy semantics change — policy version remains v4** (§7).

This document is complete and independently readable.

---

## 1. The defect being corrected

M0.5.6 §3.4 enumerated the more-specific special-purpose entries falling inside `2001::/23` (Teredo `2001::/32`, the PCP/TURN/DNS-SD anycasts, benchmarking, AMT, AS112-v6, ORCHID, ORCHIDv2, DETs) but **omitted the parent-level row of the IANA IPv6 Special-Purpose Address Registry itself**:

> `2001::/23 — IETF Protocol Assignments — RFC 2928`

That row covers the entire range under review. Its omission left the M0.5.6 explanation incomplete: the strongest single deny covering `2001::/23` was the row nobody listed. M0.5.7 corrects the explanation. The final eligibility result is unchanged (the range was already denied), and the M0.5.6 CIDR arithmetic is untouched.

## 2. Source re-verification (retrieved 2026-12-25)

- **Registry:** IANA IPv6 Special-Purpose Address Registry — https://www.iana.org/assignments/iana-ipv6-special-registry
- **Format:** TXT (`…/iana-ipv6-special-registry.txt`), **7,299 bytes**.
- **Retrieved:** 2026-12-25. **Registry Last Updated:** **2025-10-09** — confirmed unchanged from the M0.5.5/M0.5.6 review context (the M0.5.6 snapshot was Last Updated 2025-10-09; this re-fetch shows the same date).
- **SHA-256 of the fetched artifact:** `2071E0B9489233B3B93BF89C58505EFD3838374CA937784E89BF93A2CA0C37B8`.
- **Source change since the M0.5.6 review context:** none observed (same Last Updated date; the row values below match the owner-review observation).

### 2.1 The parent row, verified field-by-field against the fetched source

Exact line from the fetched TXT snapshot:

```
2001::/23         IETF Protocol Assignments        [RFC 2928]  2000-09    N/A         False [1] False [1]   False [1]   False [1] False
```

| Field | Value (verified) |
|---|---|
| Address Block | `2001::/23` |
| Name | IETF Protocol Assignments |
| RFC | RFC 2928 |
| Allocation Date | 2000-09 |
| Termination Date | N/A |
| Source | False [1] |
| Destination | False [1] |
| Forwardable | False [1] |
| Globally Reachable | False [1] |
| Reserved-by-Protocol | False |

Every field matches the owner-review observation. This is a **parent-level special-purpose registry entry covering the entire `2001::/23` prefix** — the range M0.5.6 analysed (second hextets 0x0000–0x01ff).

### 2.2 Footnote [1], quoted verbatim

```
[1] Unless allowed by a more specific allocation.
```

(The TXT snapshot also carries `[2] See [Section 5 of RFC 4380] for details.` for the TEREDO row; not relevant to the parent row.)

## 3. Precise interpretation: IANA semantics vs Lythora policy

### 3.1 What the IANA row and footnote say

The IANA row designates `2001::/23` as **IETF Protocol Assignments** (RFC 2928) with all routing-relevant booleans False and footnote [1] attached to four of the five booleans. The footnote means: the designation applies **unless a more specific allocation allows otherwise** — i.e. IANA's own semantics leave room for more-specific IETF allocations (the TEREDO `2001::/32`, the anycasts, benchmarking, AMT, AS112-v6, ORCHID, DETs rows in the same registry) to occupy sub-ranges with their own, differently-valued designations. The footnote is **not** an allow-list and **not** a statement that any particular sub-range is usable for general internet traffic; it describes how the registry's designations interact.

### 3.2 What the existing Lythora policy says (M0.5.5 rule, retained verbatim)

> "Every row of the IPv6 Special-Purpose Address Registry is a deny override, regardless of its column values. Deny overrides take precedence over positive allocation membership."

This rule is unchanged by M0.5.7. It was not weakened, reinterpreted, or replaced here.

### 3.3 How Lythora's blanket deny applies to this parent row

Under the Lythora rule, the `2001::/23` parent row is **itself a deny override covering the entire prefix**. Consequently every address inside `2001::/23` is denied by the parent row alone. The narrower special-purpose entries M0.5.6 §3.4 listed remain documented as **additional, more-specific registry entries** — they are not substitutes for the omitted parent row, and they are not needed for the denial to hold.

### 3.4 Why footnote [1] does not silently create an allow exception in Lythora's classifier

Three reasons, documented rather than assumed:

1. **The rule's precedence clause.** A more-specific *positive allocation* does not override a special-purpose deny under the current Lythora policy. Footnote [1] describes IANA registry interactions; it does not introduce a positive allocation, and even a genuinely more-specific positive allocation would not override the deny under §3.2's rule. There is no mechanism in the Lythora classifier by which a footnote on a deny row could produce an allow.
2. **Deny precedence is total.** The policy states deny overrides win over eligibility unconditionally (M0.5.4/M0.5.5/M0.5.6 retained rule). A footnote is registry metadata, not a policy input; the classifier consumes prefixes and rows, not narrative qualifiers.
3. **Fail-closed construction.** The positive-eligibility algorithm (M0.5.5/M0.5.6) admits an address only on positive membership in listed allocation prefixes **and** absence from every deny row. The parent deny row removes the "and absence" possibility for the whole range regardless of what any footnote says.

### 3.5 Why this is a stricter Lythora policy choice, not a claim about IANA

Lythora's blanket deny is **deliberately stricter** than IANA's footnote-qualified semantics: IANA says the designation applies "unless allowed by a more specific allocation"; Lythora says every special-purpose row denies, full stop. M0.5.7 does **not** claim IANA has declared every address in `2001::/23` universally unusable — IANA's footnote preserves registry-internal nuance that Lythora intentionally does not model. The distinction is documented so no future reader mistakes the Lythora rule for a restatement of IANA semantics. **No new owner decision is created or implied**: the blanket-deny rule is the already-specified policy, and this report documents its accurate application to the parent row.

## 4. Corrected explanation of `2001::/23` (supersedes M0.5.6 §3.4)

The complete deny picture inside `2001::/23` is now:

1. **Parent-level special-purpose deny (the omitted row):** `2001::/23` — IETF Protocol Assignments, RFC 2928, all booleans False with footnote [1]. Under the Lythora blanket-deny rule this row alone denies the entire prefix.
2. **More-specific special-purpose entries (M0.5.6 §3.4, retained as additional entries):** `2001::/32` (IETF Protocol Assignments, incl. TEREDO per RFC 4380/8190 — note the registry lists TEREDO as its own row immediately below the parent), `2001:1::1/128`, `2001:1::2/128`, `2001:1::3/128` (anycasts), `2001:2::/48` (benchmarking), `2001:3::/32` (AMT), `2001:4:112::/48` (AS112-v6), `2001:10::/28` (deprecated ORCHID), `2001:20::/28` (ORCHIDv2), `2001:30::/28` (DETs). Each is an additional deny; none is required for the parent-wide denial.
3. **Positive-allocation analysis (M0.5.6, unchanged):** the IANA row `2001::/23` in the *Global Unicast Address Assignments* registry is ALLOCATED but carries the partial-allocation note; it is not admitted as a positive covering prefix; the unicast snapshot contains **no** genuinely contained allocation row; remaining space is unlisted and denied by the unlisted-space rule.

**Final result (unchanged):** the entire `2001::/23` range is denied — now with the parent special-purpose row as the primary, simplest justification, and the M0.5.6 positive-allocation/unlisted analysis as the supporting layer.

### 4.1 What did NOT change (explicit confirmations)

- Parent range: second hextets **0x0000–0x01ff** (`2001::` – `2001:1ff:ffff:ffff:ffff:ffff:ffff:ffff`). Unchanged.
- All eleven previously cited prefixes (`2001:200::/23` … `2001:1c00::/22`) remain **disjoint** from the parent and are assessed independently by their own listed ALLOCATED rows. Unchanged.
- No genuinely contained positive allocation rows exist in the unicast snapshot. Unchanged.
- The eleven neighbours are not made children of `2001::/23`. Unchanged.
- The M0.5.6 CIDR arithmetic is not reopened.

## 5. Relationship to the M0.5.6 conclusion

M0.5.6 concluded "entire `2001::/23` denied" from the positive-allocation + narrower-deny + unlisted-space analysis. That conclusion **stands**. M0.5.7 adds the omitted parent row, which makes the denial more direct (one row, whole range) and completes the registry citation. The correction changes **explanation and evidence completeness**, not outcome.

## 6. Test specifications (parent-deny additions; specifications only — none run)

These extend the M0.5.6 §6 suite; each states input, parse expectation, expected decision, typed reason, and source row/rule.

| # | Input / check | Parse | Expected | Reason / source |
|---|---|---|---|---|
| P1 | First address of parent: `2001::` | Valid | **Denied** | Parent special-purpose row `2001::/23` (RFC 2928) — blanket deny |
| P2 | Last address of parent: `2001:1ff:ffff:ffff:ffff:ffff:ffff:ffff` | Valid | **Denied** | Same parent row |
| P3 | Interior address **not** inside any narrower special-purpose entry (e.g. `2001:100::1`, second hextet 0x0100 — inside the parent, outside every narrower row) | Valid | **Denied** | Parent special-purpose row alone; this is the regression case the M0.5.6 suite lacked |
| P4 | Address inside a narrower entry (e.g. `2001::1` inside `2001::/32`; `2001:2::1` inside `2001:2::/48`) | Valid | **Denied**, with the narrower entry identified in the typed reason | Narrower special-purpose rows (additional denies, not substitutes) |
| P5 | Hypothetical more-specific positive candidate inside the parent (regression specification for the blanket-deny policy) | Valid | **Denied** — deny precedence | §3.2 rule: deny overrides take precedence over positive allocation membership; footnote [1] creates no allow path (§3.4) |
| P6 | Disjoint neighbours `2001:200::1`, `2001:400::1` | Valid | **Eligible** per their own listed allocation rows, subject to all other checks | M0.5.6 §3.6; disjointness unchanged |
| P7 | Any address inheriting eligibility from the parent (unlisted or disjoint prefix claiming parent coverage) | Valid | **Denied** — no inheritance | Positive-membership is per-listed-prefix; parent is a deny row, not an eligibility source |
| P8 | Traceability assertion: footnote [1] text preserved in the record and no allow path derived from it | — | **Asserted** | §2.2, §3.4; documentation-level test |

## 7. Policy version

**Policy version remains v4.** M0.5.7 changes only: (a) the completeness of the special-purpose registry citation for `2001::/23` (the omitted parent row), (b) the footnote interpretation documentation, and (c) the test specifications in §6. The eligibility outcome for every address class is identical before and after this correction — the range was already denied under M0.5.6's analysis. Per the M0.5.6 convention (version bumps only when eligibility semantics or the eligibility set change), **no version bump is warranted**. No policy semantic change was necessary, so no owner decision arises.

## 8. Limitations and unverified items

1. The fetched snapshot is point-in-time (Last Updated 2025-10-09, re-fetched identical 2026-12-25); the CI drift gate remains the future control.
2. The blanket-deny rule's application to footnote-bearing rows is a Lythora policy choice documented here; it is not a claim about IANA's intent beyond the quoted footnote.
3. Nothing implemented or tested; §6 items are specifications.

## 9. References (retrieved 2026-12-25)

- IANA IPv6 Special-Purpose Address Registry (TXT, 7,299 bytes, SHA-256 `2071E0B9…`, Last Updated 2025-10-09): https://www.iana.org/assignments/iana-ipv6-special-registry
- RFC 2928 (IETF Protocol Assignments for `2001::/23`): https://datatracker.ietf.org/doc/html/rfc2928
- RFC 6890 (special-purpose registry semantics): https://datatracker.ietf.org/doc/html/rfc6890
- M0.5.6 IPv6 Prefix Containment report (CIDR arithmetic retained); M0.5.5 IPv6 Allocation report (blanket-deny rule).