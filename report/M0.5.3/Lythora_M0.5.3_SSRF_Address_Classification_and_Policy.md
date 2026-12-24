# Lythora M0.5.3 — SSRF Address Classification and Policy

**Date:** 2026-12-24 · **Operator:** Saffron (Perch) · **Supersedes:** `report/M0.5.2/Lythora_M0.5.2_SSRF_and_Destination_Authorization.md` §2 (the "Everything else — Allow" rows in both the IPv4 and IPv6 decision tables) and §2's implicit allow-by-omission stance. Everything else in M0.5.2 report 2 (three-check model, DNS/connection procedure, provider destination policy, error hygiene) is **retained and remains in force**. M0.5.2 preserved unmodified. Documentation-only; the policy is **not** implemented, tested, or proven effective.

Registry evidence, retrieved **2026-12-24**:
- IANA IPv4 Special-Purpose Address Registry — "Last Updated **2026-12-08**": https://www.iana.org/assignments/iana-ipv4-special-registry
- IANA IPv6 Special-Purpose Address Registry — "Last Updated **2025-10-09**": https://www.iana.org/assignments/iana-ipv6-special-registry
- Registry semantics per RFC 6890 and the registries' own column definitions (fetched above): each entry carries independent booleans **Source / Destination / Forwardable / Globally Reachable / Reserved-by-Protocol**. These properties are **not interchangeable**, and the registries warn: "Address prefixes listed in the Special-Purpose Address Registry are not guaranteed routability in any particular local or global context."

---

## 1. The defect being corrected

M0.5.2 ended both decision tables with "Everything else — Allow". Allow-by-omission is only sound if (a) the deny list is provably complete against the current registries and (b) every non-listed address is guaranteed globally routable — neither can be asserted: the registries change (the IPv4 registry was updated 2026-12-08, days before this document), a **new** special-purpose entry could appear that a stale shipped policy simply does not contain, and "not in the special-purpose registry" is not the same as "verified destination-eligible". M0.5.3 replaces omission-based allowance with **explicit eligibility**.

## 2. Destination eligibility criteria (the replacement rule)

An address is accepted as an upstream destination **only if all of the following hold**; anything else is **denied** (fail-closed). Unknown, malformed, unparseable, unclassified, or ambiguous input is denied by the same rule.

**E1 — Well-formed.** The address parses as a valid IPv4 or IPv6 literal (or is the result of resolving an authorized hostname). Malformed text, embedded zone identifiers on IPv6 (`%zone`), non-address input → deny.

**E2 — Not special-purpose (registry check).** The address does not fall within **any** prefix of the IANA IPv4 or IPv6 Special-Purpose Address Registries **as committed in the shipped, versioned policy table** (§4). Note the direction of this check: it is not "is it on the deny list?" but "is it inside any registered special-purpose block?" — every registry entry denies, regardless of its column values, because Lythora has no product reason to contact any special-purpose infrastructure.

**E3 — Not a transition/translation carrier.** The address is not an IPv4-mapped (`::ffff:0:0/96`), IPv4-compatible (`::/96`), 6to4 (`2002::/16`), Teredo (`2001::/32`), NAT64 (`64:ff9b::/96`, `64:ff9b:1::/48`), or ORCHID-form address. Rationale: these embed or translate IPv4 semantics; their inner addresses would need a second classification pass, and no legitimate media CDN destination requires them. (All are already registry entries under E2; E3 states the intent explicitly so an implementation cannot accidentally "allow" them by mishandling the registry check.)

**E4 — Destination-valid by registry attribute where the address is inside no registry block.** For addresses outside all registry blocks there is no registry attribute to consult; eligibility rests on E1–E3 plus the residual guarantee stated in §3. This is deliberate and bounded: Lythora accepts only addresses that (i) are well-formed global unicast literals, (ii) appear in no special-purpose registry, and (iii) belong to a hostname that already passed provider destination authorization (check B, unchanged). The combination — not any single check — is the authorization.

**Deny default.** Any address failing E1–E4, any registry entry the implementation cannot classify (e.g. a policy-table parse error, an unknown column shape), or any ambiguity → **deny**, with typed `AddressDenied{reason}`.

## 3. Registry property semantics (verified facts; why the columns do not rescue allow-by-omission)

From the fetched registries (2026-12-24):

- Several special-purpose entries carry **Globally Reachable = True**: IPv4 `192.0.0.9/32` (PCP Anycast), `192.0.0.10/32` (TURN Anycast), `192.31.196.0/24` (AS112-v4), `192.52.193.0/24` (AMT), `192.175.48.0/24` (DDA AS112); IPv6 `2001:1::1/128`, `2001:1::2/128`, `2001:1::3/128` (anycasts), `2001:3::/32` (AMT), `2001:4:112::/48` (AS112-v6), `2001:20::/28` (ORCHIDv2), `2001:30::/28` (DETs), `2620:4f:8000::/48` (DDA), `64:ff9b::/96` (NAT64). **Consequence:** "globally reachable" does not mean "safe to contact" — these are anycast infrastructure, relay prefixes, and translation ranges. A policy that allowed globally-reachable entries would be actively wrong.
- **Source-valid ≠ Destination-valid ≠ Forwardable ≠ Globally Reachable ≠ Reserved-by-Protocol.** Example from the registry: `127.0.0.0/8` is Reserved-by-Protocol with Destination=False; `10.0.0.0/8` is Destination-valid but Forwardable within private scopes only. Lythora's check is destination eligibility only; no other column is consulted for allowance (E2 denies every registry entry regardless).
- **The registries do not enumerate "everything that is not global unicast."** Unallocated space (e.g. IPv4 `240.0.0.0/4` is registered Reserved, but historically-unallocated blocks and future assignments exist) means absence from the registry is weaker evidence than the M0.5.2 wording implied. This is the precise limitation the assignment asked to have stated: **the registries support a complete *deny* classification (every registered block is enumerable and versioned) but not a positive *allow* classification of all remaining space.** The fail-closed alternative (§2 E2–E4 + check B) is the response; no registry semantics are invented.

## 4. Versioned policy table and maintenance

- **Policy identifier:** `lythora-ssrf-policy-v2` (2026-12-24). Bumps on any registry-driven change.
- **Content:** the complete committed set of IANA special-purpose prefixes (IPv4 + IPv6) as of the declared snapshot dates (IPv4 2026-12-08; IPv6 2025-10-09), each row: prefix, registry name, snapshot date. Plus the transition-mechanism list (E3) and the deny-by-default rule.
- **Source references:** the two registry URLs above; the registries offer machine-readable formats (XML/CSV/TXT per the registry pages) — the table is generated from those at policy-build time, not hand-typed, and the generator + input snapshot are committed for reproducibility.
- **Detection of registry changes:** a CI job (implementation milestone) fetches the registry CSV/XML snapshots and diffs against the committed table; any delta **fails the build** until the policy is reviewed and re-versioned. The application **denies unknown ranges until a reviewed policy update ships** — a registry entry absent from the shipped table is treated by the running app as "unclassified → deny" only if it happens to fall in a range the app can detect as anomalous; in practice the app cannot detect registry drift at runtime, so the control is the CI gate plus the conservative E1–E4 default: the shipped table is the authority, and staleness is bounded by release cadence and the CI diff.
- **New special-purpose range appears:** CI diff fails → policy updated → new version ships in the next app update. Until then, traffic to the new range is not specially denied by the old table, but it must still pass E1, E3, and provider destination authorization (check B) — and check B's allowlist is narrow and evidence-driven, which is the real runtime backstop against contacting newly-registered infrastructure.
- **Review procedure:** policy changes follow the dependency-ledger-style review (owner-visible diff, rationale, version bump); provider destination policy (M0.5.2 report 2 §4) remains **separate** — address classification never authorizes a hostname and hostname authorization never excuses an address check.

## 5. Treatment of every required class (consolidated table)

All of the following are **DENIED** under E2/E3 (registry-registered or transition-carrier), with the registry name as evidence:

- **IPv4:** 0.0.0.0/8 (+/32), 10.0.0.0/8, 100.64.0.0/10 (CGNAT), 127.0.0.0/8, 169.254.0.0/16, 172.16.0.0/12, 192.0.0.0/24 and its specific reservations (incl. 192.0.0.8/32, .9/32, .10/32, .170/32, .171/32), 192.0.2.0/24, 192.31.196.0/24, 192.52.193.0/24, 192.88.99.0/24 (+192.88.99.2/32), 192.168.0.0/16, 192.175.48.0/24, 198.18.0.0/15 (benchmarking), 198.51.100.0/24, 203.0.113.0/24, 240.0.0.0/4 (reserved), 255.255.255.255/32 (limited broadcast). Directed broadcast (x.y.z.255) is **denied by rule** in addition (broadcast semantics; not a separately registered block for most networks).
- **IPv6:** ::/128, ::1/128, ::ffff:0:0/96 (mapped), 64:ff9b::/96 and 64:ff9b:1::/48 (NAT64), 100::/64 (discard), 100:0:0:1::/64 (dummy), 2001::/23 (IETF protocol assignments, incl. 2001::/32 Teredo), 2001:2::/48 (benchmarking), 2001:3::/32 (AMT), 2001:4:112::/48 (AS112-v6), 2001:10::/28 (deprecated ORCHID), 2001:20::/28 (ORCHIDv2), 2001:30::/28 (DETs), 2001:db8::/32 (documentation), 2002::/16 (6to4), 2620:4f:8000::/48 (DDA), 3fff::/20 (documentation), 5f00::/16 (SRv6), fc00::/7 (ULA), fe80::/10 (link-local), ff00::/8 (multicast).
- **IPv4-compatible IPv6 (::/96 excluding listed entries):** denied by explicit rule (E3 rationale; no legitimate media destination).
- **IPv6 zone identifiers:** denied (E1).
- **Everything not matching any deny rule and passing E1/E3:** eligible **only** in combination with provider destination authorization (check B) — see §2 E4. A public IP is never described as automatically safe anywhere in this contract.

## 6. Preserved safeguards (unchanged from M0.5.2 report 2; listed so this document stands alone)

Three-check model (resolver provenance ∧ provider destination authorization ∧ network-address authorization — none substitutes for another); resolve all A/AAAA with fail-closed mixed-answer rejection; connect to the exact validated IP with original Host/SNI (no second DNS lookup); TLS verification preserved; every redirect hop fully revalidated (max 5 hops, https-only upgrades, no credentials in redirect URLs); no upstream connection pooling; proxy environment variables ignored; no Happy Eyeballs racing; provider allowlist uses label-boundary suffixes and fails closed on unlisted hosts; typed errors with host-only detail.

## 7. Provider destination policy (evidence-driven; unchanged stance, restated)

The M0.5.2 provider policy stands: versioned file, label-boundary suffix matching, **no speculative CDN hostnames** — entries are added only from recorded resolver outputs (evidence), reviewed like any policy change. Resolver provenance does **not** authorize an arbitrary public destination: check B exists precisely because provenance ≠ authorization.

## 8. Test specifications (specifications only; none run)

1. **Every committed policy range:** first address, last address, and a mid-range address of each deny row → denied.
2. **Boundary addresses:** immediately below and above each deny range (e.g. 9.255.255.255 / 10.0.0.0; 192.167.255.255 / 192.168.0.0; fc00::ffff:ffff… boundaries) → inside denied, outside not denied *by E2* (still subject to E4+check B).
3. **Transition forms:** `::ffff:127.0.0.1`, `::ffff:169.254.169.254`, `::1.2.3.4` (v4-compatible), `2002:7f00:0001` (6to4 of loopback), Teredo-prefixed, NAT64-prefixed → denied.
4. **Zone identifiers:** `fe80::1%eth0` → denied.
5. **Malformed/unknown:** garbage strings, out-of-range octets, overlong IPv6, empty input → denied (`AddressDenied{malformed}`).
6. **Mixed DNS:** one public + one denied answer → whole destination denied.
7. **DNS rebinding:** public-at-resolution, denied-at-connect fixture → connection only to validated IP (harness peer-address assertion).
8. **Redirects to denied classes:** loopback, private, link-local, metadata (`169.254.169.254`), ULA, mapped forms → each `RedirectBlocked`.
9. **New registry entry absent from shipped policy:** fixture with an unregistered-in-policy range → documents current behaviour (passes E2 against the stale table) **and** asserts the CI diff gate would catch it (build-time test, not runtime).
10. **Policy version mismatch:** app built against policy vN, registry snapshot vN+1 in CI → CI failure asserted.
11. **Provider-authorized hostname → denied addresses:** policy-listed host whose DNS answers are all denied-range → denied by check C (provenance does not override).
12. **Unapproved public hostname:** resolver output host not in provider policy → `DestinationNotAuthorized` (check B), no DNS performed.

## 9. Limitations (stated, not papered over)

- Runtime cannot detect registry drift; the controls are the CI diff gate + narrow check B + deny-by-default on anything unclassifiable.
- E4's residual guarantee (well-formed global-unicast + no registry block + provider-authorized hostname) is an engineering construction, not a mathematical proof of reachability safety; OWASP's own guidance treats blocklists as best-effort and pairs them with the allowlist posture this contract implements (check B). Reference: OWASP SSRF Prevention Cheat Sheet, https://cheatsheetseries.owasp.org/cheatsheets/Server_Side_Request_Forgery_Prevention_Cheat_Sheet.html (retrieved 2026-12-24).
- Nothing here is implemented or tested.

## 10. Supersession map

- Supersedes M0.5.2 report 2 §2 tables' final rows ("Everything else — Allow") and the allowance-by-omission stance; replaces with §2 eligibility rules and §4 versioned-policy mechanism (policy id bumped to v2).
- Retains unchanged: §1 three-check model, §3 DNS/connection procedure, §4 provider destination policy, §6 error hygiene, §7 references (registry URLs re-verified this milestone with updated dates recorded in §header).