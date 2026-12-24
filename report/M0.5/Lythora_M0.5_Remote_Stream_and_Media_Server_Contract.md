# Lythora M0.5 — Remote-Stream and Media-Server Contract

**Date:** 2026-12-23 · **Operator:** Saffron (Perch) · Corrects/extends M0.4 Target Architecture §3 and §5. Documentation-only.

## 1. The decision (Workstream B, question 1)

**Rust's loopback media server proxies all remote streams. The WebView never contacts remote URLs directly.**

Rationale (established practice; not invented guarantees):

- A single origin for all media keeps CORS, credential handling, and cancellation in one place; the webview's fetch surface stays loopback-only, shrinking the attack and confusion surface.
- Upstream credentials/headers (some resolvers return required headers) never reach WebView-visible code or logs.
- Range semantics, redirects, and timeouts are enforced server-side, identically for local and remote content — the playback backend sees one uniform stream contract.
- Direct WebView fetching would leak upstream headers into devtools, break on CORS-restricted hosts, and make cancellation unreliable across navigations.

Trade-off acknowledged: all remote bytes traverse the local process once. For a desktop player this is negligible (local loopback memcpy) and buys uniformity.

## 2. Stream registration and identity (questions 7, 9, 10)

- The resolver (§M0.4 §3) produces a `ResolvedSource`. For remote content it registers with the media server **before** playback starts: `registerStream(registration) -> { streamId, baseUrl }`, where registration carries `{ origin: "remote", url, headers?, requestId, expiresAt? }` or `{ origin: "local", path, requestId }`.
- Every registration is bound to the playback `requestId` (M0.4 §2). When a newer open supersedes an older one, the orchestrator calls `releaseStream(oldStreamId)`; the server stops accepting requests on it, aborts in-flight upstream connections, and schedules cleanup. A late resolver result for a stale requestId is dropped and its registration (if any) is released immediately. **No orphaned remote streams.**
- Stream IDs are random 128-bit values; they are capabilities, not paths.
- Server lifetime: stream entries hold no filesystem path or credential after registration is consumed into the connection layer; the TS side only ever sees `{ streamId, baseUrl }`.

## 3. Authentication (question 7) — header, not query string

- Server binds **127.0.0.1 only**, port 0 (ephemeral), per the M0.4 security report.
- Per-run random 256-bit credential. The WebView presents it as an **`Authorization: Bearer <token>` header** on every media request. Query-string tokens are rejected: they leak into server access logs, proxy logs, and browser history surfaces.
- Missing/invalid credential → **404** (not 401/403: don't confirm the stream's existence).
- CORS: the server sets `Access-Control-Allow-Origin` to the app's own webview origin only (Tauri's custom protocol origin on each platform), `Access-Control-Allow-Headers: Authorization, Range`, and handles `OPTIONS` preflight for exactly that origin. Any other `Origin` header → 403 + warn-log. No wildcard origins, ever.

## 4. Upstream fetching for remote streams (questions 2, 4, 5, 6)

Proxy rules, in order:

1. **URL validation at registration** (already enforced by the resolver): scheme http/https only; host allowlist for the declared integrations (yt-dlp-resolved hosts); rejection of non-loopback private ranges is *not* applied to the intended remote host (that's the point of remote streams) but **is** applied at every redirect (below).
2. **Header supply:** resolver-provided headers are stored server-side only, attached to upstream requests, never serialized to the WebView or logs. Log redaction covers `Authorization`, `Cookie`, `Referer`, and any header flagged sensitive at registration.
3. **Range forwarding (question 4):** a client `Range: bytes=a-b` is forwarded upstream as-is when the upstream negotiation is possible; the server streams the response through with the upstream status (206 expected) and passes `Content-Range`/`Content-Length`/`Accept-Ranges` through. Upstream 200-without-range (question 5): the server **buffers to a temporary cache file** under the app cache dir and serves ranges from it, with a size cap and eviction; if the cap is exceeded, streaming degrades to sequential delivery and the client falls back per its capability rules. Caching is per streamId, deleted on release.
4. **Redirects (question 6):** redirects are **followed manually, max 5 hops**, and **every** destination is revalidated: scheme http/https; resolved IP (post-DNS) must not be loopback (127.0.0.0/8, ::1), private (RFC1918, fc00::/7), link-local (169.254/16, fe80::/10 — covers cloud metadata), or any other prohibited range. DNS results are checked at connect time (connect to the validated IP with the original Host/SNI to prevent rebinding between check and connect where feasible). Any violating redirect → typed `RedirectBlocked` error, stream aborted. This defeats the classic redirect-to-localhost/metadata SSRF.
5. **Timeouts and limits:** connection timeout 10 s, per-read idle timeout 30 s, total stream idle abort 120 s without client reads; max 8 concurrent proxied streams; response header size cap 64 KiB; upstream body streamed with backpressure (no unbounded buffering except the §4.3 range cache, capped).
6. **No arbitrary proxying:** the server refuses registration for any URL not produced by the resolver pipeline; there is no "fetch any URL" command anywhere.

## 5. Expiring source URLs (question 3)

- Registrations carry `expiresAt` when the resolver reports one (yt-dlp formats commonly do).
- At 80% of lifetime, or on any upstream 403/410, the server emits an internal `StreamExpiring`/`StreamExpired` event to the orchestrator; the orchestrator re-runs resolution for the same source (fresh resolver call, same requestId rules) and **swaps the registration** underneath the same streamId: the WebView's `<video>`/fetch loop keeps hitting the same loopback URL; the server transparently re-resolves the upstream for subsequent requests. Mid-stream continuity: the current response finishes on the old upstream connection; new requests use the new URL.
- If refresh fails: typed `SourceExpired` error → UI offers retry; playback stops cleanly, registrations released.

## 6. Request/response lifecycle (concise)

```
orchestrator: open(source)
  → resolver.resolve()  (yt-dlp path for YouTube; local path validation otherwise)
  → mediaServer.registerStream()  → { streamId, baseUrl }   [remote only; local files register identically]
  → backend.load(baseUrl + "/stream/" + streamId, Authorization header, Range as needed)
  → playback; Range requests proxied per §4
  → on stop/change-source/expiry: releaseStream(streamId) → upstream conns aborted, cache deleted
errors: typed { NotFound, CredentialInvalid, UpstreamError{status}, RedirectBlocked,
                RangeNotSatisfiable, SourceExpired, Timeout, Cancelled }
```

## 7. yt-dlp fit

yt-dlp resolution happens entirely in the resolver/yt-dlp subsystem; it outputs a `ResolvedSource{kind:"stream-url"}` plus optional headers/expiry, which enters this contract like any remote stream. Local-file playback never touches this machinery. No downloading is a default feature (registration proxies bytes; the range cache is a playback mechanism, not a library of downloads). No cookie extraction, DRM circumvention, or credential scraping — the yt-dlp invocation set is fixed by the subsystem spec and audited.

## 8. Test requirements

**Security tests:** token-in-header enforcement; query-token rejection; 404-on-bad-credential; Origin allowlist (app origin passes, foreign origin 403s); redirect-to-loopback/private/link-local/metadata blocked at each hop (table-driven, ≥6 destinations); DNS-rebind fixture; no-credential/no-path leakage in logs (log-capture assertions); arbitrary-URL registration rejected.
**Integration tests:** range forwarding with 206/200 fallback; range-cache path; expiry refresh keeps streamId stable; stale-request registration cleanup (no orphan upstream connections — assert via connection counters); concurrent-stream cap; timeout aborts; cancellation aborts in-flight upstream mid-transfer.

## 9. References (authoritative; consulted, not invented)

- OWASP SSRF Prevention Cheat Sheet (redirect revalidation, DNS-rebinding, allowlists): https://cheatsheetseries.owasp.org/cheatsheets/Server_Side_Request_Forgery_Prevention_Cheat_Sheet.html
- MDN: Range requests / `Accept-Ranges` / 206 semantics: https://developer.mozilla.org/en-US/docs/Web/HTTP/Range_requests
- MDN: CORS protocol and preflight: https://developer.mozilla.org/en-US/docs/Web/HTTP/CORS
- RFC 9110 (HTTP semantics: Range, status codes), RFC 9111 (caching, relevant to the range cache): https://www.rfc-editor.org/rfc/rfc9110 , https://www.rfc-editor.org/rfc/rfc9111
- yt-dlp README on format/URL extraction and required-header behaviour: https://github.com/yt-dlp/yt-dlp (consulted at adoption time for the pinned version)

## 10. M0.4 disposition

Extends M0.4 §5 (which specified local streaming + token) and §3 (resolver output). No M0.4 statement is contradicted; this document makes the remote path concrete and closes the "headers/expiry/redirect" gaps. See the corrections addendum.