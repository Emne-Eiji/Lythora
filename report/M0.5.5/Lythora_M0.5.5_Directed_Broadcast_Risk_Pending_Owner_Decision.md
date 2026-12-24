# Lythora M0.5.5 — Directed-Broadcast Risk: Pending Owner Decision

**Date:** 2026-12-24 · **Operator:** Saffron (Perch) · Corrects the risk-disposition wording in `report/M0.5.4/Lythora_M0.5.4_IP_Range_and_Broadcast_Corrections.md` §2.2 and `Lythora_M0.5.4_Positive_IP_Destination_Eligibility_Policy.md` §4/§8.3, which described the directed-broadcast residual risk as an "accepted bounded residual risk". M0.5.4 preserved unmodified; this record supersedes that disposition wording.

**Status: DIRECTED-BROADCAST RESIDUAL RISK: UNACCEPTED — PENDING EXPLICIT OWNER APPROVAL.**

---

## 1. The exact technical limitation

Whether an IPv4 address is a **directed broadcast** depends on the network prefix and host bits of the target subnet (RFC 919/RFC 922 broadcast semantics): `x.y.z.w` is a directed broadcast only relative to a specific subnet whose prefix is known. Lythora's destination context at classification time is a **resolved address alone** — no remote subnet prefix, no route information, no host-bit mask. Therefore the application **cannot determine** whether an arbitrary resolved destination is a directed broadcast.

## 2. Why the final octet `.255` is not a valid classifier

A blanket denial of addresses ending in `.255` would reject legitimate, globally allocated unicast hosts: the last octet is ordinary host bits within an allocated /8 for most networks, and many real hosts end in `.255` (or the address is simply valid unicast space that happens to end that way). M0.5.4 correctly **removed** that blanket rule, and M0.5.5 keeps it removed — no heuristic is reintroduced. What cannot be removed is the **unclassifiability**: some `.255`-ending destinations inside allocated space *could* be directed broadcasts of subnets Lythora cannot see.

## 3. Why a blanket `.255` block is not being reintroduced

Rejected for the same reason M0.5.4 removed it: it denies valid eligible unicast addresses on a property (final octet) that carries no broadcast meaning without prefix context. Replacing one unsupported rule with another would repeat the defect. The limitation is documented honestly instead.

## 4. Controls that remain in force

1. **Provider destination authorization (check B):** only hostnames matching the versioned, evidence-driven provider policy may be contacted; entries are added only from recorded resolver outputs, never speculatively.
2. **Address eligibility (check C):** the address must pass positive allocation qualification (M0.5.5 IPv4/IPv6 rules), all special-purpose denies, and transition-form denies.
3. **Resolver provenance (check A):** only approved resolver flows create remote registrations.
4. All M0.5.2/M0.5.4 DNS/connection safeguards (pinning, redirect revalidation, hop cap, no pooling, no proxy env).

## 5. What risk remains, and what the controls do not prove

**Residual risk:** a resolved destination inside allocated space that is in fact a directed broadcast of some remote subnet could be contacted, because the application cannot identify it as such.

**What the controls do not prove:** the provider hostname allowlist does **not** prove directed-broadcast destinations are impossible — it constrains *which hostnames* may be resolved, not what a resolved address semantically is within allocated space. Treating check B as proof would be exactly the substitution the three-check model forbids. No known media CDN resolves to subnet-broadcast addresses, but that observation bounds the practical exposure; it is not a guarantee.

## 6. Owner decision pending

**Decision statement (factual; not made here):** the owner is asked to disposition the directed-broadcast residual risk — either **(a) accept** the bounded residual risk as described (§5), or **(b) reject** it, in which case the implementation must adopt a stricter destination model (for example, restricting upstream connections to addresses whose broadcast-class ambiguity can be excluded by construction, at the cost of compatibility). No decision is inferred from this assignment, from M0.5.4, or from any prior milestone.

## 7. Implementation/release gate

Until the owner explicitly approves or rejects the disposition:

- The residual risk is **not accepted**; no application implementation may rely on implied acceptance.
- Any implementation workstream whose design depends on contacting resolved remote destinations remains gated on this decision (recorded as an open owner gate in the open-gates/acceptance report).
- The open-gates report must retain this owner approval gate until closed by explicit owner action.

## 8. Superseded wording (exact)

| Historical clause | Existing wording | Disposition |
|---|---|---|
| M0.5.4 IP Range and Broadcast Corrections §2.2 | "Recorded as an accepted bounded residual risk — not solved" | **Replaced** — status is UNACCEPTED pending owner approval |
| M0.5.4 Positive IP policy §4 | "the residual risk is … bounded … Accepted, not solved" phrasing | **Replaced** by this record |
| M0.5.4 Positive IP policy §8.3 | "Directed-broadcast residual risk … accepted and bounded, not solved" | **Replaced** by this record |
| M0.5.4 Open Gates §8.3 | "accepted and bounded residual risk" | **Replaced**; owner gate added |

The technical content of those clauses (blanket `.255` removal; limited-broadcast retention; prefix-dependence explanation) is **retained**; only the risk *disposition* changes from "accepted" to "unaccepted pending owner approval".