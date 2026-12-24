# Lythora M0.5.1 — Decision Record (Superseding)

**Date:** 2026-12-24 · **Operator:** Saffron (Perch) · **Supersedes:** `report/M0.5/Lythora_M0.5_Decision_Record.md` §3 (playback-rate formula), §4 (remote-stream architecture summary), §5 (Linux M-L1 summary), §6 (FFmpeg/yt-dlp summary). The M0.5 file is preserved unmodified as a historical record. Documentation-only.

Classification key: **[OWNER]** owner-approved · **[TECH]** technical decision under existing owner-approved constraints · **[RECOMMEND]** recommendation still requiring owner approval · **[DEFERRED]** deferred decision.

## 1. Binding owner decisions (unchanged, restated)

Product name Lythora. Independent implementation; no reuse of inherited Glint source or uncertain-provenance material. MIT licence for Lythora-authored code. Windows → Linux → macOS; Linux released before macOS; Linux WebKitGTK MSE an early mandatory investigation. Linux FFmpeg fallback an approved architectural direction subject to verified technical and licensing feasibility. Rates 0.25×–4×; hold-Space boost 2× maximum, never slowing playback. Rust loopback media server proxies remote media; WebView never accesses arbitrary remote source URLs. No telemetry/ads/tracking. No Glint/Lumen data migration. New Lythora identity, updater endpoint, signing key. MPL-2.0 and LGPL-2.1-or-later permitted with verified compliance; GPL/AGPL need explicit owner approval; unknown/incompatible licences not approved. `review` stays documentation-only. Orphan `app` branch strategy approved (branch not created by this milestone). Code signing, Apple account, store packaging deferred.

## 2. Git strategy

**[OWNER]** Orphan `app` branch strategy approved (M0.4 Git strategy §2). Not created in M0.5/M0.5.1; no Git history altered.

## 3. Playback-rate semantics (corrected)

**[TECH]** Formula corrected from M0.5's `min(2.0, max(selectedRate, 1.0))` — which could **slow** playback from above 2× to 2× when boosting — to:

```
effectiveRate = boostActive ? max(2.0, selectedRate) : selectedRate
```

Verified against the full case table (M0.5.1 Playback-Rate Contract §4): boost raises any rate ≤2× to exactly 2×; is a no-op at ≥2×; never slows; `selectedRate` never overwritten. Pause retains boost (reviewed; reasoning in M0.5.1 contract §6). All lifecycle rules retained (idempotent keydown; blur/stop/source-change clear boost; missed keyup recovered; stale keyup dropped). Tests assert numerical `effectiveRate` values, not just transitions.

## 4. Remote-stream architecture (corrected)

**[TECH]** Two delivery paths, one credential model (M0.5.1 Remote-Stream Contract §2):

- **Fetch path** (all remote/proxied content): `fetch()` with `Authorization: Bearer <per-run credential>` + `AbortSignal` → MSE where available, else blob-URL playback. The WebView never contacts remote URLs (binding decision retained).
- **Media-element path** (local files and transcode output only): per-stream, short-lived, single-origin **capability URL** on the loopback server + Origin check — **not** a reusable query-string bearer token. Rationale: HTML media elements cannot carry custom headers (HTML Standard §4.8.11 verified), so M0.5's header-only auth was incompatible with its own `<video src>` fallback; the capability model closes the gap without reusable secrets in URLs (per-stream, idle-expiring, Origin-bound, logs redacted).
- Rejected alternatives documented (service-worker interception: no spec guarantee; Tauri asset protocol: not an authenticated proxy surface; unauthenticated loopback: prohibited).
- Residual uncertainty declared and scheduled: capability-URL path to be runtime-validated in M-L1 Track 2; pre-decided contingency (blob-URL delivery) if it fails.

**[TECH]** SSRF hardening made enforceable (M0.5.1 contract §4): validate → resolve all A/AAAA → reject any prohibited address (fail-closed on mixed answers, incl. IPv4-mapped IPv6) → **connect to the validated IP** with original Host/SNI (TOCTOU/DNS-rebinding defence) → revalidate every redirect hop (max 5) → no upstream connection pooling (fresh validation per connection). yt-dlp/CDN compatibility by allowlist-by-provenance (resolver-output URLs admitted per registration; CDN redirects pass full hop validation).

**[TECH]** Range/expiry made precise (M0.5.1 contract §5): explicit `StreamCapability` states (`FullySeekable` / `PartiallySeekable` / `SequentialOnly` / `Failed`) reported by the server — UI never infers seekability from HTTP responses; expiry refresh under stable streamId with preserved position, 3-per-60 s retry cap, cancellation-safe, stale-result-proof.

## 5. Linux M-L1 acceptance and fallback (corrected)

**[TECH]** Two tracks retained; both now use the M0.5.1 authentication architecture (Track 1: fetch path + bearer; Track 2: capability URL + Origin check; new integration tests 1.8, 2.11). **Remux-first restored:** streamcopy attempted first for every fallback input; transcoding only when the input codec is not webview-native (M0.4 decision explicitly reconciled). Track 2 gains encoder-manifest checks (2.12) and the §3.0 encoder-configuration prerequisite.

## 6. FFmpeg / yt-dlp verification (corrected)

**[TECH]** Fallback encoder configuration resolved from verified licensing facts (M0.5.1 Dependency Compliance §1–3): `libx264` prohibited (GPL); `libfdk_aac` not adopted (needs LGPLv3); two approved variants — **A:** `libopenh264` + native `aac` in MP4 (OpenH264 ledger approval required), **B:** `libvpx` VP9/VP8 + Opus in WebM (BSD, ledger-clean default). Native `aac` encoder adopted for audio. Hardware encoders excluded. CI asserts absence of `--enable-gpl/--enable-nonfree/--enable-version3` and prohibited encoders. **Release-blocking condition:** if no compliant configuration is producible on both targets, the Linux release for affected formats is blocked pending owner encoder-licensing decision. yt-dlp requirements unchanged from M0.5 (pinned version, full bundle inventory, own-CI provenance, checksum-verified updates).

## 7. Inherited licence-file disposition (unchanged from M0.5, restated)

**[TECH]** `LICENSES/MIT-Upstream.txt`: remove at clean-room completion (no legitimate remaining function). `LICENSE`: retain with copyright line rewritten to Lythora. `NOTICE`/`PROVENANCE.md`: retain as documents, rewrite for clean-room state. `THIRD_PARTY_NOTICES.md`: regenerate from the dependency ledger. Historical Glint detail lives in `report/` only. Execution deferred to completion.

**[DEFERRED]** Exact `LICENSE` copyright-holder string (owner input at completion).

## 8. Clean-room boundary (unchanged from M0.5, restated)

**[TECH]** Prospective boundary per M0.5 Clean-Room Boundary report and M0.5.1 traceability: historical M0.2/M0.3 inspection of Glint source acknowledged as part of the record; implementation agents work only from approved specs, public documentation, and dependency records; provenance ledger mandatory; pre-acceptance gates (blob-disjointness, similarity review, identity sweep, dependency check). Wording standard: "independently implemented replacement with documented provenance controls." No legal clean-room guarantee claimed.

## 9. Deferred / future owner inputs (not blockers)

- **[DEFERRED]** Code-signing certificate budget — first Windows release milestone.
- **[DEFERRED]** Apple developer account — macOS milestone (after Linux gate).
- **[DEFERRED]** Store packaging — deferred indefinitely unless revived.
- **[DEFERRED]** `LICENSE` copyright-holder string — at clean-room completion.
- **[RECOMMEND]** At application-branch publication: owner chooses `app` as-is vs renamed `main`, and whether the default branch switches from `review`.
- **[RECOMMEND]** Fallback encoder variant choice (A: OpenH264/MP4 vs B: VP9/WebM) is resolved by the dependency ledger at implementation time; if the ledger rejects OpenH264, Variant B proceeds without further owner input (it is ledger-clean). Owner input is needed **only** if both variants fail (§5 blocking condition).

## 10. Explicitly not decided here

No implementation started. No branch created. No dependency adopted. No file deleted or edited in the application tree. Nothing authorizes M0 implementation; the owner reviews M0.5/M0.5.1 first.