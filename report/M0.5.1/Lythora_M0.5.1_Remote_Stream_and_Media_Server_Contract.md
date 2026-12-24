# Lythora M0.5.1 — Remote-Stream and Media-Server Contract (Superseding)

**Date:** 2026-12-24 · **Operator:** Saffron (Perch) · **Supersedes:** `report/M0.5/Lythora_M0.5_Remote_Stream_and_Media_Server_Contract.md` in its entirety (all sections; this document is complete and independently readable). The M0.5 file is preserved unmodified as a historical record. Documentation-only; no implementation.

Covers Workstream B (media-server authentication vs HTML media elements), Workstream C (SSRF/DNS-rebinding hardening), and Workstream E (range capability states and expiry recovery).

---

## 1. The defect being corrected

M0.5 required an `Authorization: Bearer` header on every media request but also specified the Linux fallback as a plain `<video src="...">`. **These are incompatible**: per the HTML Standard's media load algorithm, media elements fetch their resource with a fixed request configuration; page script cannot attach arbitrary request headers (such as `Authorization`) to a media element's fetches, and the `crossorigin` attribute only selects CORS mode, not headers. (Verified against the HTML Standard, §4.8.11 "Media elements" and the media load algorithm: https://html.spec.whatwg.org/multipage/media.html#media-elements — the attribute surface is `src`, `crossorigin`, `preload`, etc.; there is no header mechanism.) A header-authenticated loopback server would therefore reject every `<video src>` request, and the M0.5 fallback could never have played.

## 2. Decision: two delivery paths, one credential model

The contradiction is resolved by splitting delivery into **two explicitly defined paths**, both authenticated by the same per-run capability credential, neither exposing reusable secrets in URLs or logs:

### Path 1 — Fetch path (all remote/proxied content; MSE where available)

The WebView fetches media bytes via `fetch()` with the `Authorization` header and an `AbortSignal`, then feeds the webview's playback pipeline:

- **MSE available** (Windows/WebView2 always; Linux when the M-L1 gate passes): streamed `fetch()` → `ReadableStream` → `SourceBuffer.appendBuffer()` segments. Range semantics are handled by the fetch layer (explicit `Range` headers per segment), so seeking is exact and cancellation is immediate (`AbortSignal` aborts both the fetch and the upstream connection).
- **MSE unavailable** (the Linux fallback case): streamed `fetch()` of a **progressively playable, faststart MP4** produced by the transcode fallback, buffered into a `Blob` (or chunked appends where memory allows) and handed to `<video>` via `URL.createObjectURL(blob)`. This is the standard blob-URL playback pattern; the `<video>` element then loads from a same-document blob URL that requires **no** network request and therefore no headers. Memory bounds: blob path is capped (see §7) and used only for content the transcode fallback already bounded.

`fetch()` supports arbitrary request headers, `Range`, `AbortSignal`, and streaming bodies (MDN: https://developer.mozilla.org/en-US/docs/Web/API/Fetch_API ; ReadableStream: https://developer.mozilla.org/en-US/docs/Web/API/ReadableStream ). This is the path that carries the security contract; it is used for **all** remote content on **all** platforms.

### Path 2 — Media-element path (local files and transcode output only, loopback URLs, short-lived scoped capability)

Plain `<video src>` is retained **only** for content served from the loopback media server where the request cannot carry headers: local files and transcode-fallback output. Authentication for this path uses a **narrowly scoped, single-use-per-stream capability URL token** — not a reusable bearer token:

- Each stream registration mints a **per-stream, randomly generated 128-bit capability** embedded in the stream's loopback URL path (`/stream/<streamId>/<capability>`). The capability is:
  - **Per-stream:** valid only for that one streamId; useless for any other stream.
  - **Short-lived:** expires when the playback request is released, superseded (requestId staleness), or after an idle timeout (default 120 s without requests); expiry is enforced server-side.
  - **Single-origin:** the server additionally checks the `Origin`/`Referer` header the media element *does* send, against the app's own webview origin allowlist; mismatch → 404.
  - **Not a bearer credential:** it grants access to exactly one already-authorized stream for a bounded time. It cannot be used to enumerate, list, or open other streams. Leakage risk is bounded to "someone on the same machine who guesses the URL within the stream's lifetime" — the same threat model as any local media player's loopback server, and strictly better than M0.5's reusable query token, which the assignment prohibits reintroducing.
- **Why this is acceptable and not a weakening:** M0.5's stated reasons for rejecting query tokens were log leakage and reusability. Both are addressed: (a) the capability is per-stream and expires with the stream, so a logged URL is worthless after release/expiry; (b) server access logs redact the path segment after `/stream/<id>/` (logged as `/stream/<id>/<redacted>`); (c) the reusable run-wide bearer credential still exists and is still required for **every fetch-path request** — the capability URL is not a second master key.
- **Upstream credentials never appear in any URL.** The capability authorizes access to the *local* stream; the upstream URL, headers, and any signed query parameters stay server-side. The WebView never sees an upstream URL at all (proxy architecture unchanged from M0.5 §1).

### What was evaluated and rejected

| Alternative | Why rejected |
|---|---|
| Reusable query-string bearer token (M0.5's original) | Explicitly prohibited by the assignment; reusable secret in URLs/logs |
| Service Worker intercepting media-element requests to inject headers | Service workers do not control media-element fetches reliably across Chromium/WebKit; interception of `<video>` loads is not guaranteed by any spec we can rely on; adds a fragile layer. (No authoritative source promises this; not adopted.) |
| Tauri custom-protocol (asset protocol) for media | Tauri's built-in asset protocol serves files, not authenticated proxied streams, and its range-support story is not documented as a guarantee we can rely on for remote proxying; using it would split the security model. Kept out of scope. |
| Unauthenticated loopback | Prohibited by the assignment; also unnecessary once the capability model exists |
| WebView fetches remote URLs directly | Violates the binding owner decision (WebView must not access arbitrary remote source URLs) |

**Uncertainty declared:** the capability-URL path (Path 2) relies on standard media-element + loopback behaviour that is well-established but has not been runtime-validated on Ubuntu 24.04/Fedora WebKitGTK in this milestone (no builds permitted). M-L1 Track 2 (§ of the Linux contract) explicitly tests this exact pattern — a `<video src>` pointed at the authenticated loopback media server — so the residual risk is scheduled for early validation, not hidden. If M-L1 Track 2 fails, the fallback becomes blob-URL delivery for transcode output as well (Path 1's no-header pattern), which removes the capability-URL path entirely; that contingency is pre-decided so the gate cannot stall the release.

## 3. Server contract (unchanged core, tightened)

- Bind **127.0.0.1 only**, port 0 (ephemeral).
- **Fetch path:** `Authorization: Bearer <per-run 256-bit credential>` required on every request; missing/invalid → 404 (no existence confirmation). Query-string credentials rejected.
- **Media-element path:** per-stream capability in the URL path + Origin check (§2 Path 2); missing/expired/mismatched → 404.
- CORS: `Access-Control-Allow-Origin` = the app's webview origin only; `Access-Control-Allow-Headers: Authorization, Range`; `OPTIONS` preflight handled for exactly that origin; foreign `Origin` → 403 + warn-log. No wildcards.
- Stream registration bound to playback `requestId`; supersede → release old stream, abort its upstream connections, delete its cache; stale registrations dropped. No orphan streams.
- Server access logs redact: capability path segments, `Authorization`, `Cookie`, `Referer`, upstream URLs' query strings, and any header flagged sensitive. Log-hygiene tests assert this.
- No arbitrary proxying: only URLs produced by the resolver pipeline can be registered; no "fetch any URL" command exists anywhere.

## 4. SSRF and DNS-rebinding: enforceable connection-time requirements (Workstream C)

Every upstream connection (initial and every redirect hop) follows this mandatory sequence. There are no "where feasible" qualifiers; each step is a testable control.

1. **Parse and validate the destination before any network I/O:** scheme ∈ {http, https}; host present; port ∈ {80, 443} unless an explicit per-integration allowlist says otherwise.
2. **Resolve DNS once; inspect all A and AAAA results.** Reject the connection if **any** returned address is prohibited. Mixed answers (some permitted, some prohibited) → **reject the whole destination** (fail-closed; a rebinding attacker only needs one bad answer to win, so any-bad rejects). Resolver errors (SERVFAIL, NXDOMAIN, timeout) → typed `DnsFailure`, no connection attempt.
3. **Prohibited address set (all rejected):**
   - IPv4: `127.0.0.0/8` (loopback), `10.0.0.0/8`, `172.16.0.0/12`, `192.168.0.0/16` (private), `169.254.0.0/16` (link-local, covers cloud metadata), `0.0.0.0/8`, `100.64.0.0/10` (CGNAT), `224.0.0.0/4` (multicast), `240.0.0.0/4` (reserved), `255.255.255.255/32`.
   - IPv6: `::1` (loopback), `fc00::/7` (unique-local), `fe80::/10` (link-local), `::` (unspecified), multicast `ff00::/8`, and **IPv4-mapped/compatible IPv6 forms of any prohibited IPv4 address** (`::ffff:127.0.0.1`, `::127.0.0.1`, etc. — the address is normalized to its IPv4 equivalent before the check).
   - Any IANA special-use range capable of reaching local infrastructure (per the OWASP SSRF cheat sheet's guidance to reject loopback, link-local, private, multicast, and special-purpose addresses: https://cheatsheetseries.owasp.org/cheatsheets/Server_Side_Request_Forgery_Prevention_Cheat_Sheet.html ).
4. **Connect to the validated IP, not the hostname.** The TCP/TLS connection is made to the specific validated address; the original hostname is preserved for TLS SNI, certificate verification, and the HTTP `Host` header. This eliminates the second, unchecked DNS lookup between validation and connection (the OWASP-recommended "connect to the validated IP while preserving the original hostname" pattern, illustrated by curl's `--resolve`). **No uncontrolled second resolution is permitted anywhere in the stack** (no HTTP-client default resolver fallback; the connector is pinned).
5. **TLS verification unchanged:** certificate must validate against the original hostname (RFC 9110 semantics; standard TLS hostname verification is preserved because SNI/verification use the hostname while the socket uses the IP).
6. **Redirects:** followed manually, **max 5 hops**; every destination re-validated through steps 1–4 (including DNS re-resolution and re-pinning, because a redirect may name a different host whose addresses must be checked afresh); prohibited schemes on redirect → reject. Any hop violating policy → typed `RedirectBlocked`, stream aborted, no partial proxying of the blocked hop.
7. **Revalidation on every new connection:** connection reuse is **disabled for upstream connections** — each new upstream request (including range re-requests after cache eviction) performs steps 1–6 fresh. Rationale: pooled connections outlive DNS validation windows and are the classic rebinding vector; for a desktop player the cost (one DNS lookup per stream segment batch) is acceptable. If pooling is ever introduced, it requires a per-connection validation TTL (≤ 60 s) and re-validation on TTL expiry — documented as a future optimization, not current behaviour.
8. **Time-of-check/time-of-use (TOCTOU) statement:** step 4's IP pinning is the TOCTOU defence — the address checked in step 3 is the address connected to in step 4; DNS cannot change the outcome between them. This directly addresses the DNS-rebinding class described by OWASP ("checking DNS answers separately does not prevent DNS rebinding … use an HTTP client mechanism that connects to the validated IP").

### yt-dlp / CDN compatibility

- **Permitted upstream hosts are determined by the resolver output, not by a static domain list:** the yt-dlp subsystem returns the exact stream URLs it extracted; those URLs' hosts are admitted for that registration only. This is an allowlist-by-provenance (the URL came from the pinned, audited yt-dlp pipeline), which satisfies OWASP Case 1 ("requests only to identified applications") without freezing a brittle domain list.
- **CDN host variation:** YouTube/CDN redirects legitimately move between hosts (e.g. `googlevideo.com` → CDN edge hosts). These are handled by the redirect path (§4.6): each hop's host need not be in the original registration's host set, but **every** hop must pass the full prohibited-address validation. The redirect allowlist is therefore "any public host that passes §4.3", bounded by the 5-hop cap — legitimate CDNs pass; local/private targets never do.
- **Prohibited local/private destinations remain blocked at every hop** regardless of who suggested them.
- **Failure reporting:** `RedirectBlocked`/`DnsFailure`/`UpstreamError` errors carry a sanitized reason code and the *failed hop's host only* (never full URLs with query strings, never credentials). User-facing text names no sensitive detail.

### Security tests (mandatory)

1. DNS rebinding fixture: hostname resolves to a public IP at check time and a loopback IP at connect time → connection must go to the validated public IP only (pinning proof: assert the socket's peer address in a test harness).
2. Mixed DNS answer (one public + one loopback A record) → destination rejected, no connection attempted.
3. IPv4-mapped IPv6 (`::ffff:10.0.0.1`, `::ffff:169.254.169.254`) → rejected.
4. Redirect chains: 6 hops → rejected at hop 6; redirect to `127.0.0.1`, `169.254.169.254`, `fc00::1`, `::ffff:192.168.1.1` → each rejected with `RedirectBlocked`.
5. Connection reuse: two sequential segment requests → two fresh DNS validations (assert validation counter == 2).
6. Log redaction: full log capture during a proxied stream contains no capability segment, no `Authorization` value, no upstream query string.
7. Arbitrary-URL registration rejected; fetch-path requests without the bearer credential → 404; foreign `Origin` → 403.

## 5. Range capability states and expiry recovery (Workstream E)

### 5.1 Upstream servers that ignore Range (exact behaviour)

Per RFC 9110/9111 (successors to RFC 7233; verified: https://datatracker.ietf.org/doc/html/rfc9110 ), a server MAY ignore `Range` and respond 200 with the full representation. When the upstream ignores Range:

- **Playback may begin** (sequential delivery from byte 0), **but the stream is declared `SequentialOnly`** — the server knows seeking is not supported by the upstream.
- **Seeking is unavailable.** The server does not fabricate 206 responses from a non-range-supporting upstream.
- **Caching:** the server may buffer the consumed prefix to the per-stream range cache (cap: 512 MiB per stream, app-wide cap 2 GiB) to support backward re-reads within the cache window; the cache is a playback mechanism, deleted on stream release.
- **Cache limit reached:** oldest cached regions evicted (LRU); eviction never breaks an in-flight forward read.
- **Representation to UI/core:** the server reports an explicit **`StreamCapability`** state per streamId:

| State | Meaning | UI behaviour |
|---|---|---|
| `FullySeekable` | upstream honours Range (206) or local file | full seek UI |
| `PartiallySeekable` | cache window supports backward seeks within buffered region only | seek restricted to buffered region; UI shows limited seek |
| `SequentialOnly` | upstream ignored Range; no cache-backed seek | seek disabled; progress-only UI |
| `Failed` | terminal error | error UI with typed reason + retry |

  The playback core and UI **must not infer seekability from an HTTP response**; they read `StreamCapability` from the server's registration/status event. This closes the M0.5 gap where "sequential delivery" was allowed without an explicit capability contract.
- **Safe resume after interruption:** on interruption of a `SequentialOnly` stream, the server reconnects from byte 0 of the upstream (upstreams that ignore Range cannot be resumed mid-stream by this server); the core preserves the user's playback position and re-opens the stream, resuming playback at the preserved position once enough prefix is re-buffered. Position preservation is the core's job (requestId-bound); the server guarantees only honest capability reporting.

### 5.2 Expiring URLs: full recovery lifecycle

1. **Detection:** upstream 403/410 on any request, or `expiresAt` (resolver-provided) reaching 80% of lifetime → `StreamExpiring`/`StreamExpired` internal event.
2. **Refresh under stable streamId:** the orchestrator re-runs resolution for the same source (same requestId rules); on success the server swaps the upstream registration **under the same streamId and same WebView-facing URL** (fetch path) or same capability URL (media path, until expiry forces a re-registration event). The WebView's in-flight requests keep hitting the same loopback URL; the current response finishes on the old upstream connection, new requests use the new upstream.
3. **Position preservation:** the core holds `currentMs`; refresh never resets it. After swap, playback continues from the preserved position (the new upstream serves from byte 0 or a range the server requests to align with the preserved position when the new URL supports Range).
4. **Retry of the failed request:** the request that triggered refresh is retried once automatically after swap succeeds.
5. **Retry limit:** automatic refresh-and-retry cycles are capped at **3 per streamId per 60 s**. Exceeding → `SourceExpired` terminal error (prevents refresh loops against a revoked source).
6. **Repeated expiry:** each cycle counts against the cap; after cap, terminal error with typed reason `SourceExpired{attempts}`.
7. **Refresh failure:** resolver error or still-expiring URL after refresh → terminal `SourceExpired`; UI offers retry (a user-initiated retry resets the counter as a new playback request).
8. **Cancellation during refresh:** refresh runs under the stream's requestId/AbortSignal; cancellation (stop, source change, supersede) aborts the refresh, releases any partial registration, and the stale result is dropped by the requestId check — **an old refresh can never overwrite a newer source**.
9. **Log hygiene:** resolver output (signed URLs, headers) never enters logs; refresh events log only `{streamId, attempt, outcome}`.
10. **requestId/streamId interaction:** streamId is stable across refreshes (WebView-facing identity); requestId identifies the playback request that owns the registration — refresh inherits the current requestId, and any refresh result carrying a stale requestId is discarded.

### 5.3 Expiry/recovery tests (mandatory)

1. Successful refresh: 403 → refresh → swap → retry succeeds; streamId and WebView URL unchanged (assert); position preserved ±1 s.
2. Repeated expiration: 4 refresh cycles → terminal `SourceExpired{attempts:3}` after cap; no infinite loop.
3. Failed refresh: resolver error → terminal error; UI retry creates a fresh request.
4. Cancellation mid-refresh: stop during refresh → no orphan registration, no state mutation from the stale result.
5. Concurrent requests during swap: requests arriving mid-swap are served by the new upstream without error.
6. Stale-response guard: refresh result with old requestId applied after a source change → dropped; new source unaffected.
7. `SequentialOnly` end-to-end: stub upstream ignoring Range → capability reported `SequentialOnly` → seek UI disabled → interruption resumes at preserved position.

## 6. Lifecycle summary (complete, replaces M0.5 §6)

```
open(source)
  → resolver.resolve()                      [yt-dlp for YouTube; local validation otherwise]
  → mediaServer.registerStream(reg, requestId)
       → { streamId, url, capability? }     [url = loopback /stream/<id>; media path adds capability]
  → backend:
       fetch path:  fetch(url, {Authorization, Range, signal}) → MSE or blob
       media path:  <video src=url[/capability]>               [local files / transcode output]
  → playback; ranges proxied per §4/§5; capability state reported per §5.1
  → expiry per §5.2 (refresh under stable streamId, capped retries)
  → stop / changeSource / supersede: releaseStream → upstream conns aborted, cache deleted,
    capability invalidated; stale requestId results dropped
errors (typed): NotFound, CredentialInvalid, DnsFailure, RedirectBlocked, UpstreamError{status},
  RangeNotSatisfiable, SourceExpired{attempts}, SequentialOnly, Timeout, Cancelled, RateUnsupported
```

## 7. Bounds and limits (consolidated)

| Limit | Value |
|---|---|
| Redirect hops | 5 |
| Concurrent proxied streams | 8 |
| Per-stream range cache | 512 MiB |
| App-wide cache | 2 GiB |
| Blob-URL fallback (Path 1, no-MSE) | per-stream cap 1 GiB; above cap → refuse with typed `TooLargeForBlobFallback` (transcode output is bounded by its own settings) |
| Connection timeout / idle read / total idle | 10 s / 30 s / 120 s |
| Capability URL idle expiry | 120 s |
| Refresh cycles | 3 per 60 s per streamId |
| Response header cap | 64 KiB |

## 8. References (verified this milestone)

- HTML Standard §4.8.11 Media elements (media-element request surface; no custom-header mechanism): https://html.spec.whatwg.org/multipage/media.html#media-elements
- MDN Fetch API (headers, Range, AbortSignal, streaming bodies): https://developer.mozilla.org/en-US/docs/Web/API/Fetch_API
- MDN ReadableStream (streaming consumption, cancel): https://developer.mozilla.org/en-US/docs/Web/API/ReadableStream
- OWASP SSRF Prevention Cheat Sheet (resolve-and-validate, connect to validated IP with original Host/SNI, reject special-use ranges, revalidate redirects; DNS-rebinding warning): https://cheatsheetseries.owasp.org/cheatsheets/Server_Side_Request_Forgery_Prevention_Cheat_Sheet.html
- RFC 9110 (HTTP semantics; Range/206/416) and RFC 9111 (caching): https://datatracker.ietf.org/doc/html/rfc9110 , https://datatracker.ietf.org/doc/html/rfc9111 (RFC 7233 obsoleted; semantics verified via the RFC 9110 fetch, which retains the 206/416/Accept-Ranges model)
- Tauri 2 docs (webview/protocol surface reviewed; asset protocol deliberately not used for media): https://v2.tauri.app/ (specific CORS page returned 404 at fetch time; no claim made from it)

## 9. Supersession map

- Supersedes M0.5 Remote-Stream contract §1 (delivery decision, unchanged in substance but re-grounded), §2 (registration, extended with capability model), §3 (authentication, **replaced** by §2–3 above), §4 (proxy rules, **replaced** by §4 enforceable sequence), §5 (expiry, **replaced** by §5.2), §6 (lifecycle, replaced by §6), §8 (tests, replaced by §4/§5 test lists), §10 (disposition).
- Unchanged binding decisions: proxy architecture (WebView never contacts remote URLs), no arbitrary proxying, no credential exposure to WebView, no downloading as default feature, no cookie/DRM/credential handling.