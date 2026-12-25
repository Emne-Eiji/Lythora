# Lythora M0.5.8 — Special-Purpose Parent Deny and Footnote Interpretation (Corrected Wording)

**Date:** 2026-12-25 · **Operator:** Saffron (Perch) · **Supersedes:** `report/M0.5.7/Lythora_M0.5.7_Special_Purpose_Parent_Deny_and_Footnote_Interpretation.md` §3.1 (the overly restrictive "more-specific IETF allocations" characterization of footnote [1]) and any directly dependent explanatory wording repeating the same narrow characterization. M0.5.7 is preserved unmodified as historical evidence; M0.5.8 is the current wording for the corrected footnote interpretation. **No M0.5.7 technical conclusion is reversed; no policy semantics or eligibility result changes.** Documentation-only; precision correction, not a policy change.

This document is complete and independently readable.

---

## 1. The wording defect being corrected

M0.5.7 §3.1 stated:

> "The footnote means: the designation applies **unless a more specific allocation allows otherwise** — i.e. IANA's own semantics leave room for more-specific **IETF allocations** (the TEREDO `2001::/32`, the anycasts, benchmarking, AMT, AS112-v6, ORCHID, DETs rows in the same registry) to occupy sub-ranges with their own, differently-valued designations."

The quoted IANA footnote itself says only:

> "Unless allowed by a more specific allocation."

It uses the **generic** phrase "a more specific allocation". It does not restrict the exception to allocations described as IETF allocations. M0.5.7's wording imported an "IETF" restriction that the footnote does not contain. M0.5.8 corrects the wording; nothing else changes.

## 2. Corrected interpretation (supersedes M0.5.7 §3.1)

The IANA row designates `2001::/23` as **IETF Protocol Assignments** (RFC 2928) with all routing-relevant booleans False and footnote [1] attached to four of the five booleans. The footnote's generic language means: **the designation applies unless a more specific allocation allows otherwise — IANA's registry semantics leave room for more-specific allocations to carry their own designations.** The more-specific entries listed in the registry (the TEREDO `2001::/32`, the PCP/TURN/DNS-SD anycasts, benchmarking, AMT, AS112-v6, ORCHID, DETs rows) **illustrate** this distinction; **the footnote itself does not restrict the exception to allocations described as IETF allocations.** The footnote is **not** an allow-list, **not** a guarantee of general internet reachability for any sub-range, and **not** a general-purpose allow mechanism; it describes how the registry's designations interact.

Three points preserved, per the assignment:

1. The footnote uses the generic phrase **"more specific allocation"** (quoted exactly, §3 below).
2. More-specific registry entries **illustrate** how more-specific allocations may have their own designations.
3. The footnote itself **does not limit the exception to IETF allocations**.

## 3. The footnote, quoted exactly (unchanged)

From the IANA IPv6 Special-Purpose Address Registry TXT snapshot (source metadata preserved from M0.5.7; no re-fetch discrepancy):

```
[1] Unless allowed by a more specific allocation.
```

### 3.1 Source metadata (preserved from M0.5.7; verified unchanged)

| Item | Value |
|---|---|
| Registry | https://www.iana.org/assignments/iana-ipv6-special-registry |
| Registry Last Updated | 2025-10-09 |
| Retrieval date | 2026-12-25 |
| Format | TXT |
| Artifact size | 7,299 bytes |
| SHA-256 | `2071E0B9489233B3B93BF89C58505EFD3838374CA937784E89BF93A2CA0C37B8` |

The parent row remains: `2001::/23` — IETF Protocol Assignments — RFC 2928 — allocated 2000-09 — Termination N/A — Source/Destination/Forwardable/Globally Reachable all **False [1]** — Reserved-by-Protocol **False**. (The row's *name* "IETF Protocol Assignments" is an IANA registry designation and is unchanged; the correction concerns only the footnote's generic exception language, not the row's identity.)

## 4. IANA registry semantics vs Lythora policy (distinction retained)

### 4.1 What IANA's row and footnote say (corrected, generic)

IANA's registry semantics leave room for more-specific allocations to carry their own designations; the footnote's exception is stated generically ("a more specific allocation"), not as an IETF-only exception. The registry's more-specific entries illustrate the mechanism. IANA does not, through this footnote, declare any sub-range usable for general internet traffic, nor create an allow-list.

### 4.2 What the existing Lythora policy says (M0.5.5 rule, retained verbatim)

> "Every row of the IPv6 Special-Purpose Address Registry is a deny override, regardless of its column values. Deny overrides take precedence over positive allocation membership."

Unchanged by M0.5.8. Not weakened, reinterpreted, or replaced.

### 4.3 How Lythora's blanket deny applies to the parent row

Under the Lythora rule, the `2001::/23` parent row is **itself a deny override covering the entire prefix**: every address inside `2001::/23` is denied by the parent row alone. The narrower special-purpose entries remain **additional** entries, not substitutes for the parent row, and are not needed for the denial to hold.

### 4.4 Why the footnote does not create an allow exception in Lythora's classifier

1. **Precedence clause.** A more-specific *positive allocation* does not override a special-purpose deny under the current Lythora policy. The footnote's generic language changes nothing here: even a genuinely more-specific allocation would not override the deny.
2. **Deny precedence is total.** Deny overrides win over eligibility unconditionally. A footnote is registry metadata, not a policy input; the classifier consumes prefixes and rows, not narrative qualifiers.
3. **Fail-closed construction.** The positive-eligibility algorithm admits an address only on positive membership in listed allocation prefixes **and** absence from every deny row. The parent deny row removes the "and absence" possibility for the whole range.

### 4.5 Why this is a stricter Lythora policy choice, not a claim about IANA

Lythora's blanket deny is **deliberately stricter** than IANA's footnote-qualified semantics. M0.5.8 does **not** claim IANA declared every address in `2001::/23` universally unusable, and the corrected generic wording does not soften Lythora's rule in any way. **No new owner decision is created or implied.**

## 5. The `2001::/23` analysis (unchanged conclusions)

- Parent range: second hextets **0x0000–0x01ff** (`2001::` – `2001:1ff:ffff:ffff:ffff:ffff:ffff:ffff`). Unchanged.
- All eleven previously cited prefixes (`2001:200::/23` … `2001:1c00::/22`) remain **disjoint** from the parent and are assessed independently by their own listed ALLOCATED rows. Unchanged.
- No genuinely contained positive allocation rows exist in the unicast snapshot. Unchanged.
- The IANA row `2001::/23` in the Global Unicast Address Assignments registry (ALLOCATED, partial-allocation note) is not admitted as a positive covering prefix; remaining space is unlisted and denied. Unchanged.
- **Final result (unchanged): the entire `2001::/23` range is denied** — primary justification the parent special-purpose row (§4.3), supported by the positive-allocation/unlisted-space analysis.
- The M0.5.6 CIDR arithmetic is not reopened or modified.

## 6. Test specifications (carried from M0.5.7 §6; unchanged; specifications only — none run)

P1–P8 of the M0.5.7 parent-deny suite remain the governing specifications (first/last address denied; interior address outside narrower entries denied by the parent row alone; narrower-entry denial with identification; deny-precedence regression over a hypothetical more-specific positive candidate; disjoint neighbours independently assessed; no eligibility inheritance from the parent; footnote traceability assertion). M0.5.8 adds no new tests and changes none: the wording correction does not alter any classification behaviour. The footnote-traceability assertion (P8) now references the corrected generic interpretation of §2 above.

## 7. Policy version

**Policy version remains v4.** M0.5.8 changes only the interpretation wording of footnote [1] (§3.1 of M0.5.7). No eligibility outcome, deny rule, or classifier behaviour changes. No version bump is warranted; no policy semantic change occurred, so no owner decision arises.

## 8. Scope confirmations

- **Precision correction only.** No policy change; no eligibility change; no new findings; source metadata preserved exactly (§3.1).
- No change to: Rust Instant documentation/version traceability; Windows QPC or Linux CLOCK_BOOTTIME discussion; SSRF policy or address eligibility; FFmpeg, yt-dlp, media playback, or Linux MSE requirements; any implementation, test code, or runtime behaviour.
- M0.5.5 and M0.5.6 remain preserved and are not rewritten. M0.5.7 remains preserved as historical evidence.
- All M0.5.8 test references are specifications; none executed; none marked passed.

## 9. References

- IANA IPv6 Special-Purpose Address Registry (metadata as §3.1; footnote quoted verbatim in §3): https://www.iana.org/assignments/iana-ipv6-special-registry
- RFC 2928; RFC 6890: https://datatracker.ietf.org/doc/html/rfc2928 , https://datatracker.ietf.org/doc/html/rfc6890
- M0.5.7 parent-deny report (superseded in §3.1 wording only); M0.5.6 IPv6 containment report (CIDR arithmetic retained); M0.5.5 IPv6 allocation report (blanket-deny rule).