# Lythora M0.5.2 — SSRF and Destination Authorization (Superseding)

**Date:** 2026-12-24 · **Operator:** Saffron (Perch) · **Supersedes:** `report/M0.5.1/Lythora_M0.5.1_Remote_Stream_and_Media_Server_Contract.md` §4 (SSRF/proxy rules) and its yt-dlp/CDN compatibility section. The M0.5.1 file is preserved unmodified. Documentation-only; no implementation; no runtime or test results claimed.

This contract is complete and independently readable. Companion: capability security (report 1), Blob fallback (report 4), recovery (report 5).

---

## 1. Three distinct authorizations (the defect being corrected)

M0.5.1 treated "the URL came from the resolver" as sufficient destination authorization. It is not. A resolver's provenance says *who produced the URL*; it does not say the URL's destination is safe to contact. The contract now separates three checks, **all three of which must pass** before any upstream connection:

1. **Resolver provenance.** The registration originated from the pinned yt-dlp pipeline or local-file validation (never from arbitrary app input, never from a user-typed URL in the current scope). Provenance admits the *request*, not the destination.
2. **Destination authorization.** The destination host is authorized by the **provider destination policy** (§4): either an exact-host allowlist entry or a label-boundary domain-suffix match against the active, versioned provider policy for the source kind (currently: `youtube`). A resolver output whose host matches no policy entry is **refused**, not proxied.
3. **Network-address authorization.** Every resolved address (initial and every redirect hop) passes the address-classification policy (§2) and the connection procedure (§3).

A public IP is not automatically safe (it may be the user's own router, a NAS, a cloud-metadata endpoint behind a public-looking hostname, or a rebinding target); a resolver-produced URL is not automatically trusted (a compromised or confused resolver can emit any host).

## 2. Versioned address-classification policy

Policy version: **`lythora-ssrf-policy-v1`** (2026-12-24). Data source of truth: the **IANA Special-Purpose IP Address Registries** (IPv4: https://www.iana.org/assignments/iana-ipv4-special-registry , last updated 2026-12-08 per the registry page; IPv6: https://www.iana.org/assignments/iana-ipv6-special-registry , last updated 2025-10-09). Underlying RFCs: RFC 6890 (special-purpose registries), RFC 4291 (IPv6 addressing), RFC 5735/8190 updates. **Keeping current:** the policy is encoded as a data table (prefix → decision), reviewed at every dependency-audit cycle and whenever the IANA registries change (the registry pages are versioned; a CI-time diff against the committed table is the recommended refresh mechanism — an implementation gate, not performed here). Default stance for any address **not** in a globally-routable registry entry: **deny** (fail-closed).

### 2.1 IPv4 decision table (deny unless listed as allow)

| Range | Registry name (IANA) | Decision | Reason |
|---|---|---|---|
| 0.0.0.0/8 | This network | **Deny** | Reserved-by-protocol; can address local stack |
| 10.0.0.0/8 | Private-Use (RFC 1918) | **Deny** | Private |
| 100.64.0.0/10 | Shared Address Space (RFC 6598, CGNAT) | **Deny** | Carrier NAT; can reach CPE infrastructure |
| 127.0.0.0/8 | Loopback | **Deny** | Local services, metadata endpoints |
| 169.254.0.0/16 | Link Local (RFC 3927) | **Deny** | Cloud metadata (169.254.169.254), link-local services |
| 172.16.0.0/12 | Private-Use | **Deny** | Private |
| 192.0.0.0/24 (+ specific /29, /32s within) | IETF Protocol Assignments (RFC 6890 §2.1) | **Deny** | Protocol-assigned; includes NAT64/DNS64 discovery (192.0.0.170/171), PCP/TURN anycast |
| 192.0.2.0/24 | Documentation TEST-NET-1 | **Deny** | Not globally routable; spoofing vector |
| 192.31.196.0/24, 192.52.193.0/24, 192.88.99.0/24, 192.175.48.0/24 | AS112 / AMT / 6to4-relay / DDA | **Deny** | Special-purpose anycast/relay infrastructure |
| 192.168.0.0/16 | Private-Use | **Deny** | Private |
| 198.18.0.0/15 | Benchmarking (RFC 2544) | **Deny** | Not for production traffic |
| 198.51.100.0/24 | Documentation TEST-NET-2 | **Deny** | Documentation |
| 203.0.113.0/24 | Documentation TEST-NET-3 | **Deny** | Documentation |
| 224.0.0.0/4 | Multicast (RFC 3171/5771 family) | **Deny** | Multicast amplification surface |
| 240.0.0.0/4 | Reserved (RFC 1112 §4) | **Deny** | Future use |
| 255.255.255.255/32 | Limited broadcast (RFC 8190/919) | **Deny** | Broadcast |
| **Everything else** | — | **Allow** | Globally routable unicast; still subject to §3 connection procedure |

### 2.2 IPv6 decision table

| Range | Registry name (IANA) | Decision | Reason |
|---|---|---|---|
| ::/128 | Unspecified | **Deny** | |
| ::1/128 | Loopback | **Deny** | |
| ::ffff:0:0/96 | IPv4-mapped | **Deny as IPv6; normalize and re-classify as the embedded IPv4** | The mapped form must be checked against the IPv4 table, not waved through |
| 64:ff9b::/96, 64:ff9b:1::/48 | IPv4-IPv6 Translat. (NAT64) | **Deny** | Translation prefixes can carry embedded prohibited v4 addresses; deny outright |
| 100::/64 | Discard-Only (RFC 6666) | **Deny** | |
| 100:0:0:1::/64 | Dummy (RFC 9780) | **Deny** | |
| 2001::/23 (incl. 2001::/32 TEREDO, anycasts) | IETF Protocol Assignments | **Deny** | |
| 2001:2::/48 | Benchmarking (RFC 5180) | **Deny** | |
| 2001:3::/32 | AMT | **Deny** | |
| 2001:4:112::/48 | AS112-v6 | **Deny** | |
| 2001:10::/28 | Deprecated ORCHID | **Deny** | |
| 2001:20::/28 | ORCHIDv2 | **Deny** | |
| 2001:30::/28 | Drone Remote ID DETs | **Deny** | |
| 2001:db8::/32 | Documentation (RFC 3849) | **Deny** | |
| 2002::/16 | 6to4 (RFC 3056) | **Deny** | Embedded v4 address must be checked separately; deny outright to avoid the parsing surface |
| 2620:4f:8000::/48 | DDA AS112 | **Deny** | |
| 3fff::/20 | Documentation (RFC 9637) | **Deny** | |
| 5f00::/16 | SRv6 SIDs (RFC 9602) | **Deny** | |
| fc00::/7 | Unique-Local (RFC 4193) | **Deny** | Private |
| fe80::/10 | Link-Local Unicast (RFC 4291) | **Deny** | |
| ff00::/8 | Multicast | **Deny** | |
| **Everything else** | — | **Allow** | Globally routable; subject to §3 |

IPv4-compatible IPv6 (`::/96` excluding the entries above) is not a registered special-purpose block but embeds v4 addresses; policy: **deny** `::/96` outright (no legitimate media CDN uses it; removes the transition-mechanism parsing surface).

### 2.3 Normalization rules (before classification)

- IPv4-mapped/compatible IPv6 → extract embedded IPv4, classify against §2.1, deny if the embedded address is denied (and the wrapper is denied regardless).
- IPv6 zone identifiers (`fe80::1%eth0`) → **deny** (zone identifiers indicate link-local intent; no media CDN needs them).
- Trailing-dot hostnames and uppercase → canonicalize (lowercase, strip single trailing dot) **before** host checks; IDNA: reject hostnames containing non-ASCII characters outright for the current scope (YouTube/CDN hosts are ASCII; punycode adds a parsing surface with no benefit). Malformed IDNA → typed `DestinationRejected`.
- IP literals as destinations: classified directly by §2 tables (a URL like `https://1.2.3.4/...` is still subject to the same deny list); no special exemption.

## 3. DNS and connection procedure (enforceable; M0.5.1 principles retained and tightened)

Every upstream connection (initial and each redirect hop) executes:

1. **Parse/validate:** scheme ∈ {http, https}; host present; reject userinfo-in-URL destinations (credentials in URLs are never accepted from resolver output); port ∈ {80, 443} unless the provider policy explicitly lists otherwise.
2. **Canonicalize host** (§2.3). Non-ASCII → reject.
3. **Destination authorization** (§4 provider policy) — before any DNS.
4. **Resolve all A and AAAA records once.** Fail-closed rules:
   - Any denied address in the answer set → **reject the whole destination** (mixed public/private answers are rejected; one poisoned answer must not be able to win).
   - Empty answer, SERVFAIL, NXDOMAIN, timeout → typed `DnsFailure`; no connection attempt.
   - **DNS TTL/cache behaviour:** the resolver layer performs no caching beyond a per-connection lifetime; each new upstream connection re-resolves (see pooling rule). Rationale: TTL-aware caching reintroduces the TOCTOU window the pinning exists to close; the DNS-query cost per segment batch is acceptable for a desktop player.
   - **DNS change during an active stream:** irrelevant by construction — the active connection is already pinned to a validated address; the *next* connection re-validates from scratch.
5. **Connect to the exact validated address** (IP pinning): the TCP/TLS socket connects to the chosen IP; TLS SNI, certificate verification, and the HTTP `Host` header use the original hostname. **No second DNS lookup is permitted anywhere in the stack** (the HTTP client's default resolver is disabled for these connections).
   - **Multiple validated addresses:** sequential attempt is permitted (try address 2 only if address 1's connection fails, re-validating is not needed since all were validated in step 4 of the same resolution).
   - **Happy Eyeballs / parallel racing:** **not permitted** for v4/v6 racing (both addresses were validated in the same resolution, so racing adds no security value but complicates the audit trail; sequential is simpler and sufficient). Parallel attempts across *redirect-retry* are likewise disallowed.
   - **Proxy environment variables:** the connector **ignores** `HTTP_PROXY`/`HTTPS_PROXY`/`ALL_PROXY`/`NO_PROXY` and any platform proxy configuration for media-server upstream connections. Rationale: a proxy env var is an uncontrolled destination and a credential-exposure channel; the app's traffic is direct. (A future corporate-proxy feature would need its own owner-approved design; recorded as out of scope.)
6. **TLS:** certificate must validate against the original hostname (standard verification; no `danger` accept-any mode exists in the codebase design).
7. **Limits:** connect timeout 10 s; header cap 64 KiB; per-read idle 30 s; total idle abort 120 s; response body streamed with backpressure; max 8 concurrent proxied streams (M0.5.1 values retained).
8. **Redirects:** manual following, **max 5 hops**; each hop re-executes steps 1–7 (fresh DNS, fresh pinning). Hop rules:
   - Scheme change (http↔https) on redirect: **allowed only to https** (downgrade refused).
   - Port change: must land on an allowed port (80/443 or policy-listed).
   - Credentials in a redirect URL (`https://user:pass@host/`): **reject the hop**.
   - IP-literal redirect destinations: classified by §2 (allowed only if the literal passes).
   - Scheme change to non-HTTP(S) (e.g. `file:`, `data:`): reject.
   - Redirect loop detection: repeated (host, path) pair within a chain → reject at hop 3.
9. **No upstream connection pooling** (M0.5.1 retained): each new upstream request performs steps 1–8 fresh. If pooling is ever introduced: per-connection validation TTL ≤ 60 s + re-validation on expiry, documented as a future change requiring its own review.

## 4. Provider destination policy (yt-dlp / CDN)

A **versioned, per-provider policy file** (data, not code) lives in the app's resources; current scope: one provider, `youtube`. Structure:

```yaml
# lythora-destination-policy-v1.yaml  (policy version recorded in build manifest)
providers:
  youtube:
    exact_hosts: []                      # empty until pinned by evidence
    suffix_allow:                        # label-boundary suffix matches
      - "googlevideo.com"
      - "ytimg.com"
      - "youtu.be"
    notes: "CDN host variation observed in practice is expected to appear
            under googlevideo.com and edge hosts; entries are added only
            with evidence (recorded resolver outputs), never speculatively."
```

Rules:

- **Suffix matching is label-boundary:** `googlevideo.com` matches `r1---sn-abc.googlevideo.com` but **not** `evilgooglevideo.com` or `googlevideo.com.evil.net` (the match must be on whole labels; implemented as exact-or-`.`-preceded suffix on the canonicalized lowercase host).
- **Exact hosts** are used for hosts that must never suffix-match (e.g. an API host that should not admit arbitrary subdomains).
- **Newly observed CDN hosts fail closed:** an unlisted host produces typed `DestinationNotAuthorized{host}` (host logged, never the full URL), the stream fails with a clear user message ("this video's source host is not yet supported"), and the event is recorded for policy review. **The application never auto-adds hosts.** Policy updates ship with app updates (versioned files), reviewed like any other dependency change.
- **User-supplied URLs:** out of current scope (YouTube only via resolver). If generic-URL support is ever added, it requires its own owner-approved design with a broader (but still policy-governed) destination model — recorded as a future decision, not made here.
- **Resolver output is still required** (provenance check 1): a policy-listed host appearing in a registration that did not come from the yt-dlp pipeline is refused.

## 5. Test matrix (comprehensive; specifications only — no tests have been run)

Address classification (per class, deny-proof):
1. Each §2.1 denied IPv4 range: representative address → rejected (e.g. 10.1.2.3, 100.64.1.1, 127.0.0.1, 169.254.169.254, 172.16.0.1, 192.0.2.1, 192.168.1.1, 198.18.0.1, 198.51.100.1, 203.0.113.1, 224.0.0.1, 240.0.0.1, 255.255.255.255).
2. Each §2.2 denied IPv6 range: `::1`, `::`, `64:ff9b::1`, `100::1`, `2001:db8::1`, `2002::1`, `fc00::1`, `fe80::1`, `ff02::1`, `3fff::1`, `5f00::1`.
3. IPv4-mapped IPv6: `::ffff:127.0.0.1`, `::ffff:10.0.0.1`, `::ffff:169.254.169.254` → rejected via embedded-v4 rule.
4. IPv4-compatible: `::1.2.3.4` → rejected.
5. Zone identifier: `fe80::1%eth0` → rejected.
6. Trailing dot + uppercase host → canonicalized and processed (allow case for a clean public host).
7. Malformed IDNA / non-ASCII host → rejected.
8. IP-literal destination in a prohibited range → rejected; in an allowed range → processed.

DNS/connection:
9. Mixed answer (one public + one loopback A record) → whole destination rejected.
10. DNS rebinding fixture (public at resolution, loopback at connect) → socket connects only to the validated IP (assert peer address in harness).
11. DNS change mid-stream → active connection unaffected; next connection re-validates (counter assertion).
12. Proxy env var injection (`HTTPS_PROXY=http://127.0.0.1:9`) → ignored; direct connection asserted.
13. Happy Eyeballs absence: v4+v6 answers → sequential attempt order asserted (no parallel race).

Redirects:
14. Redirect to loopback / private / IPv6 link-local (`fe80::1`) / cloud metadata → each rejected (`RedirectBlocked`).
15. Redirect to a different **public** host **not** in the provider policy → rejected (`DestinationNotAuthorized`).
16. Redirect to an approved CDN host (policy-listed, public addresses) → allowed, with full per-hop validation.
17. Scheme downgrade http→https allowed; https→http refused; `file:`/`data:` refused.
18. Port change to non-80/443 refused unless policy-listed.
19. Credentials-in-redirect-URL refused.
20. Redirect loop (same host/path repeated) → rejected by hop-3 rule; hop-limit (6th hop) → rejected.

Destination policy:
21. Unapproved CDN hostname (e.g. `cdn.evil.example`) from resolver output → `DestinationNotAuthorized`; stream fails with typed error; no connection attempted.
22. Approved CDN hostname resolving to a prohibited address (e.g. policy host with A record 10.0.0.1) → rejected by §2 (provenance does not override address policy).
23. Suffix-boundary tests: `x.googlevideo.com` allowed; `googlevideo.com.evil.net` refused; `evilgooglevideo.com` refused.

## 6. Error reporting hygiene

Typed errors: `DnsFailure`, `DestinationNotAuthorized{host}`, `AddressDenied{rangeName}`, `RedirectBlocked{hop}`, `DnsRebindSuspected` (pinning-harness only). User-facing messages name no full URLs, no query strings, no credentials, no capability material. Logs carry the host and policy version only.

## 7. References (verified this milestone)

- IANA IPv4 Special-Purpose Address Registry (fetched; last updated 2026-12-08): https://www.iana.org/assignments/iana-ipv4-special-registry
- IANA IPv6 Special-Purpose Address Registry (fetched; last updated 2025-10-09): https://www.iana.org/assignments/iana-ipv6-special-registry
- RFC 6890 (Special-Purpose IP Address Registries): https://datatracker.ietf.org/doc/html/rfc6890
- RFC 4291 (IPv6 Addressing Architecture): https://datatracker.ietf.org/doc/html/rfc4291
- OWASP SSRF Prevention Cheat Sheet (resolve-and-validate; connect to validated IP with original Host/SNI; reject special-purpose ranges; DNS-rebinding warning): https://cheatsheetseries.owasp.org/cheatsheets/Server_Side_Request_Forgery_Prevention_Cheat_Sheet.html
- RFC 9110 (HTTP semantics, redirects): https://datatracker.ietf.org/doc/html/rfc9110

**Unverified/deferred:** the concrete YouTube CDN host list (must be pinned from recorded resolver outputs at implementation time — the policy file ships empty-ish by design); Rust resolver/connector crate choice and its API for IP-pinned connects (implementation milestone task; the contract specifies behaviour, not crate names).

## 8. Supersession map

- Supersedes M0.5.1 Remote-Stream Contract §4 entirely (proxy rules restated and tightened here), including the "allowlist-by-provenance" CDN model (replaced by the three-check model) and the "where feasible"-free but now fully tabulated address policy.
- Unchanged: proxy architecture, fetch-path auth, timeout/limit values, redirect cap of 5, no-pooling rule.