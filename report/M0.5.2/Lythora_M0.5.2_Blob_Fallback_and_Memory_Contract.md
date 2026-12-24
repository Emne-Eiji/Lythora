# Lythora M0.5.2 — Blob Fallback and Memory Contract (Superseding)

**Date:** 2026-12-24 · **Operator:** Saffron (Perch) · **Supersedes:** `report/M0.5.1/Lythora_M0.5.1_Remote_Stream_and_Media_Server_Contract.md` §2 Path 1's blob-URL fallback and §7's "Blob-URL fallback … 1 GiB per-stream cap" row. M0.5.1 preserved unmodified. Documentation-only; no performance measurements are claimed or invented.

This contract is complete and independently readable.

---

## 1. The defect being corrected

M0.5.1 permitted "Blob URL fallback" for the no-MSE case with a 1 GiB per-stream cap, implying a Blob URL is a lightweight substitute for progressive streaming. It is not:

- A `Blob` holds its bytes in memory. Creating a Blob from a fully-buffered response means the **entire payload is resident in WebView memory before playback can begin** (or at least before the element can play from it).
- `URL.createObjectURL(blob)` produces a same-document URL; the media element then reads from the in-memory Blob. There is no progressive delivery, no range-on-disk semantics, and no natural resume.
- For a large or slow source, this produces unacceptable startup latency (wait for the whole file) and memory pressure (file-size-order residency), and on low-memory systems can fail outright.
- **A 1 GiB cap is not evidence that 1 GiB is safe for every system.** The cap bounds worst case; it does not make the path appropriate for large media.

## 2. The four delivery paths, compared (required distinctions)

| Property | 1. Complete Blob buffering | 2. Streaming fetch into MSE | 3. Native media-element delivery (capability URL) | 4. Disk-backed temporary buffering |
|---|---|---|---|---|
| Playback before full download? | **No** — full response buffered first | **Yes** — segments appended as they arrive | **Yes** — media element streams with ranges | Depends on implementation; not a WebView-native capability |
| Memory implication | O(file size) resident | O(buffer window) — bounded by eviction | O(network buffer) managed by the element | O(disk), small RAM |
| Disk implication | None | None | None | O(file size) on disk |
| Range support | Via re-fetch of the Blob URL (in-memory) | Explicit per-segment Range fetches | Media element issues ranges natively | Server-side range serving |
| Cancellation semantics | Abort fetch; revoke URL | AbortSignal cancels fetch + upstream | Stream release invalidates capability | Delete temp files on release |
| Cleanup semantics | `revokeObjectURL` + GC | SourceBuffer removal + fetch abort | Server-side release | Explicit file deletion |
| Max supported size | Bounded by memory (see §3) | Bounded by buffer policy (M0.5.1 caps retained) | Effectively unbounded (streaming) | Bounded by disk + cache policy |
| Startup latency | Full-download latency | First-segment latency (low) | First-bytes latency (low) | Transcode/remux latency |
| Low-memory behaviour | Allocation failure / OOM risk | Graceful (window bounded) | Graceful | Graceful (disk-bound) |

**Conclusion:** Blob buffering is a **small-file fallback only**. It is never the path for large remote media. Large remote media uses MSE (path 2) where available; where MSE is unavailable on a target, the pre-decided fallback is the **transcode/fallback pipeline producing a bounded progressive file served through the media server (path 3)** — not Blob buffering of an arbitrary large source.

## 3. Memory accounting for the Blob fallback (if retained at all)

The Blob fallback is retained **only** under these conditions; otherwise it is disabled:

- **Per-stream in-flight Blob cap: 256 MiB** (payload bytes). Rationale: a conservative bound for a desktop webview on the reference class (≥8 GB RAM) where the webview itself already consumes several hundred MB; 256 MiB leaves headroom for the element, decoded frames, and the rest of the app. **This is an engineering bound, not a benchmark result.**
- **Concurrent Blob streams: 1.** No parallel Blob buffering (the player opens one media source at a time by design).
- **Shared budget:** the 256 MiB counts against an app-wide WebView media budget of **512 MiB** (the MSE buffer window's eviction policy and the Blob path share this ceiling; the server-side range cache remains separate, M0.5.1 §7).
- **Cap semantics:** payload bytes only. Browser/WebView overhead (decoded frames, element internals) is **not** counted and is the reason the payload cap is conservative.
- **Cleanup:** Blob revoked and dereferenced on playback stop, source change, stream release, and application shutdown; on crash, the WebView process teardown reclaims it (no persistent residue). No Blob is ever persisted to disk.
- **Memory pressure / allocation failure:** if the Blob allocation fails or the webview reports pressure, the path **refuses** (typed `BlobFallbackUnavailable`) and the core falls back to path 3 (transcode pipeline) or surfaces the error — it never retries blindly and never degrades to unbounded buffering.

## 4. Exact permit/refuse conditions

**Permit Blob fallback only when all hold:**
1. The target's MSE path is unavailable (capability module verdict) **and**
2. The source is a **local file** or a transcode-pipeline output of bounded size (i.e. content Lythora already controls and can size), **and**
3. The known/declared size is ≤ 256 MiB, **and**
4. No other Blob stream is in flight.

**Refuse when any holds:**
1. The source is an arbitrary **remote** stream of unknown or large size (the normal YouTube/remote case) — remote content must use MSE or the transcode pipeline; Blob-buffering an unbounded remote download is exactly the failure mode this contract exists to prevent.
2. Size > 256 MiB or unknown with no bounded producer.
3. Memory budget exhausted or allocation failure.
4. Concurrent Blob stream already active.

**User-facing error behaviour on refusal:** typed error with a clear message ("this content is too large for offline buffering; using streaming playback" or the terminal failure), never a silent hang or an indefinite spinner.

## 5. Is it small-files-only? (explicit answer)

**Yes.** The Blob fallback is a **small-file, controlled-content fallback** (local files / bounded transcode outputs ≤ 256 MiB) for targets without MSE. **Large remote media must use MSE or the transcode/media-server path.** This is a scope restriction, stated plainly, replacing M0.5.1's unqualified "Blob URL fallback … 1 GiB" row.

## 6. References (verified this milestone)

- WHATWG Fetch Standard (response body streaming, `response.body` as a ReadableStream; abort semantics): https://fetch.spec.whatwg.org/
- MDN `Blob` / `URL.createObjectURL` (Blob holds bytes in memory; object URL is a same-document reference): https://developer.mozilla.org/en-US/docs/Web/API/Blob , https://developer.mozilla.org/en-US/docs/Web/API/URL/createObjectURL_static
- MDN `ReadableStream` (streaming consumption, cancel): https://developer.mozilla.org/en-US/docs/Web/API/ReadableStream
- MDN `fetch()` (streaming responses): https://developer.mozilla.org/en-US/docs/Web/API/Fetch_API

**Unverified/deferred:** WebKitGTK memory behaviour under large Blobs on the target builds (an M-L1 observation, not a claim); whether Tauri's WebView exposes any memory-pressure signal to the app (implementation-time investigation; until then, allocation-failure handling is the guard).

## 7. Supersession map

- Supersedes M0.5.1 Remote-Stream Contract §2 Path 1 blob clause and §7 Blob row (replaced by the bounded, conditions-gated model here).
- Unchanged: MSE as the primary no-headers path, proxy architecture, capability/media-element path (governed by report 1), recovery (report 5).