# Lythora M0.5.2 — Media-Element Authentication and Capability Security (Superseding)

**Date:** 2026-12-24 · **Operator:** Saffron (Perch) · **Supersedes:** `report/M0.5.1/Lythora_M0.5.1_Remote_Stream_and_Media_Server_Contract.md` §2 "Path 2" (media-element path) and all Origin-check requirements derived from it. The M0.5.1 file is preserved unmodified as a historical record. Documentation-only; no implementation, no runtime claims.

This contract is complete and independently readable. Companion documents: SSRF/destination authorization (M0.5.2 report 2), Blob fallback (report 4), Sequential recovery (report 5).

---

## 1. The defect being corrected

M0.5.1's media-element path authenticated with a per-stream capability URL **plus an Origin-header check**. That check assumed a media-element request reliably carries an `Origin` header matching the app's webview origin. It does not.

**Verified fact (MDN Origin header reference, fetched this milestone):** user agents add `Origin` to cross-origin requests and to same-origin requests **except GET/HEAD**; and explicitly: "Cross-origin images and media data, including that in `<img>`, `<video>` and `<audio>` elements" are listed as cases where the value **may be null** — i.e. the header can be absent or `null` for exactly the request class we depend on. Source: https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Origin (MDN's description of the Fetch Standard's origin-header algorithm; the Fetch Standard itself defines when Origin is appended: https://fetch.spec.whatwg.org/ — "Origin" is a forbidden request header name that script cannot set, and its inclusion is governed by the fetch algorithm per request mode and method).

Consequences:

1. An Origin-allowlist check would either **reject legitimate media requests** (no Origin sent) or, if "absent Origin" were allowed, provide **no origin security at all** — an attacker-supplied page could also trigger a request without Origin. Origin therefore cannot be the authorization signal for the media-element path.
2. A `crossorigin="anonymous"` attribute does not help: it changes CORS mode, but a cross-origin GET/HEAD in no-cors mode still omits Origin for media, and the app's WebView origin is not a cross-origin HTTP origin in the Tauri custom-protocol sense on all platforms.

## 2. Corrected design: capability-only bearer authentication for the media-element path

**Terminology correction (per the assignment):** what M0.5.1 called a "capability" is, in security terms, a **bearer capability URL**: possession of the URL grants access. This document uses the accurate term: **short-lived, per-stream bearer capability URL**. It is reusable for multiple requests during its defined lifetime; that is stated explicitly and is not a defect — the security properties come from unguessability, narrow scope, and short lifetime, not from single-use semantics (range requests and media-element retries legitimately issue many requests per stream).

**The media-element path authenticates with the bearer capability URL alone. No Origin check is performed, and none is required.** The security model:

| Property | Control |
|---|---|
| Unguessability | 128-bit CSPRNG capability per stream (16 random bytes, base64url); the stream ID alone grants nothing |
| Narrow scope | The capability authorizes exactly one streamId, for its registered media type only; no listing, no enumeration, no other streams |
| Time limitation | Hard expiry: invalidated on stream release, playback-request supersede, application shutdown, or 120 s idle (whichever first); server enforces; an expired capability yields 404 |
| Binding | Bound to the **stream** (streamId + capability pair). Not bound to WebView session (media elements cannot present session state); the playback-request binding is enforced indirectly: when the owning requestId is superseded, the server invalidates the stream and its capability together |
| Reuse within lifetime | Permitted and required (range requests, retries, buffer refills). Each request must still present the matching capability; mismatch → 404 |
| Confidentiality | Capability appears only in the loopback URL handed to the app's own webview code; never in logs (redacted), never in error messages, never in diagnostics, never in upstream requests |

**Why this is sound without Origin:** the threat the Origin check would defend against is "another local page/process tricking the webview into requesting the media URL". That threat is bounded by (a) the URL containing an unguessable 128-bit secret that exists only inside the app's own JS heap and the webview's internal request, (b) loopback-only binding (127.0.0.1), (c) short lifetime with active invalidation. A malicious local process that can read the app's memory or the webview's request log is outside this threat model (it could read the bearer credential on the fetch path too). This matches the standard loopback-service pattern; no specification is being violated, and no guarantee is overclaimed.

**What was rejected:**

- Origin allowlist (this section 1: unreliable for media requests).
- Referer check (same unreliability class; media-element Referer follows referrer policy and is not an authorization signal).
- Reusable query token (prohibited; the capability is per-stream and short-lived, which is materially different and stated as such).
- Service-worker header injection (no specification guarantee for media-element loads).

## 3. CORS configuration (explicit, per platform)

The media-element path is **same-document, no-CORS** by construction: the WebView loads `http://127.0.0.1:<port>/stream/<id>/<capability>` from a page whose origin is the Tauri custom protocol (Windows: `http://tauri.localhost`; Linux/macOS Tauri 2: `tauri://localhost` or the platform's asset/custom-protocol origin — **the exact origin strings per platform are an implementation-time verification item, recorded as a gate, not asserted here**). Because the media-element path sends no credentials and requires no CORS headers to function (media elements may load cross-origin resources without CORS unless `crossorigin` is set — the `crossorigin` attribute is **not** set on these elements), the server needs no CORS headers for this path at all.

The **fetch path** (report 2's Path 1) does require CORS: `Access-Control-Allow-Origin` set to the app's own webview origin (exact per-platform value = implementation gate above), `Access-Control-Allow-Headers: Authorization, Range`, preflight handled for that origin only, foreign Origin → 403.

Server behaviour matrix (both paths):

| Condition | Behaviour |
|---|---|
| Origin present and equal to the app's allowed origin(s) | Normal processing (fetch path) |
| Origin absent | Normal processing for media-element path (capability governs); fetch path unaffected (CORS governs) |
| Origin present but foreign, on the fetch path | 403 + warn-log |
| Origin present but foreign, on the media-element path | **Ignored** (not an authorization signal; logging a warn is permitted) |
| Malformed/duplicated Origin header | Ignored for authorization; logged as a protocol anomaly (rate-limited) |
| Missing/expired/mismatched capability | 404 (no existence confirmation) |
| Missing/invalid bearer credential (fetch path) | 404 |

## 4. Redirects, ranges, retries, reloads (request-property preservation)

- **Range requests:** media elements issue ranged GETs to the same URL; the capability is path-embedded, so every ranged request carries it automatically. Range semantics per RFC 9110 (unchanged from M0.5.1 §5).
- **Retries/reloads:** media elements retry the same URL on transient failure; the capability remains valid until expiry/release, so retries work without re-authentication. A retry arriving after expiry gets 404 → typed `CapabilityExpired` → the core triggers re-registration (new capability, same streamId) or terminal error per the expiry contract.
- **Redirects:** the media server never redirects media-element requests to another origin. Upstream redirects happen server-side only (report 2 §4); the WebView-visible URL never changes mid-stream. Cross-origin redirect of a media-element request would drop nothing security-relevant because the capability was already consumed at the loopback origin — but Lythora's design emits no such redirects.
- **Stream release / source change / shutdown:** server invalidates the stream and capability atomically; subsequent requests 404; in-flight responses are cancelled.
- **Application restart:** all capabilities die with the process (they live in server memory only; never persisted). A restart produces new registrations and new capabilities.

## 5. Logging, redaction, and disclosure protections

- Access logs: the capability path segment is always redacted (`/stream/<id>/<redacted>`); the full request URL with capability is never logged.
- Error messages to the UI: never contain the capability or full media URL; typed errors only (`CapabilityExpired`, `StreamGone`, …).
- Diagnostics/crash reports: the app's diagnostics bundle excludes the media-server URL table (design rule; verified at implementation by log-capture tests).
- Referrer surface: media-element requests to loopback carry no meaningful Referrer (loopback origin); the app sets no cross-origin navigation from the webview that could leak the URL.
- Upstream: capabilities never appear in upstream requests; upstream credentials never appear in WebView-visible URLs (binding decision, unchanged).

## 6. M-L1 runtime test matrix (mandatory; results not claimed here)

Per target (Ubuntu 24.04, Fedora), in the **actual Tauri WebView runtime** (not a plain browser):

| # | Scenario | Expected (fail-closed) |
|---|---|---|
| 1 | Valid capability, plain `<video src>` load | Plays |
| 2 | Capability correct but stream released | 404; playback fails with typed error; no partial playback |
| 3 | Capability expired (idle > TTL) | 404; re-registration or terminal error per contract |
| 4 | Cross-stream substitution (capability of stream A used on stream B's URL) | 404 |
| 5 | Garbage capability (same length, wrong value) | 404 |
| 6 | Range requests after initial load (seek) | Served; capability still valid |
| 7 | Repeated requests (10 reloads) | All served within TTL; no false single-use rejection |
| 8 | Origin observed in practice | **Recorded** whether Origin is present/absent/null for media requests on this WebKitGTK build (evidence for §1; contract does not depend on it) |
| 9 | Wrong Origin injected (test harness sends foreign Origin) | Media path unaffected (ignored); fetch path with foreign Origin → 403 |
| 10 | Application restart mid-stream | Old capability dead; new registration works |
| 11 | Fetch path with/without bearer credential | With: plays; without: 404 |
| 12 | Fetch path foreign Origin | 403 |

Every failure case must demonstrate fail-closed behaviour. If the matrix shows the media-element path cannot be made to work reliably on a target (e.g. the webview refuses the loopback URL pattern), the pre-decided contingency stands: route that path's content through the fetch path (blob-URL delivery, report 4) and retire the media-element path for that target. **No runtime result is claimed in this document.**

## 7. References (verified this milestone)

- MDN, Origin header (when Origin is/ isn't sent; media elements may yield null; forbidden header): https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Origin
- WHATWG Fetch Standard (Origin as forbidden request header; fetch metadata origin algorithm; request modes): https://fetch.spec.whatwg.org/
- WHATWG HTML Standard §4.8.11 Media elements (no custom-header mechanism on media requests): https://html.spec.whatwg.org/multipage/media.html#media-elements
- RFC 9110 (Range/206 semantics): https://datatracker.ietf.org/doc/html/rfc9110
- OWASP SSRF cheat sheet (loopback-service context): https://cheatsheetseries.owasp.org/cheatsheets/Server_Side_Request_Forgery_Prevention_Cheat_Sheet.html

**Unverified/deferred:** exact per-platform Tauri WebView origin strings; WebKitGTK media-request header behaviour on Ubuntu 24.04/Fedora (test 8 above records it; the design does not depend on it).

## 8. Supersession map

- Supersedes M0.5.1 Remote-Stream Contract §2 Path 2 (Origin check removed; capability-only bearer model), §3 (server behaviour matrix restated here), §5.3 tests (restated here with the Origin scenarios reframed as evidence-gathering, not authorization).
- Unchanged: fetch path (bearer credential), proxy architecture, no arbitrary proxying, expiry/refresh lifecycle (report 5 governs recovery), all binding owner decisions.