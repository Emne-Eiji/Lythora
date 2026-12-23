# Lythora M0.4 — Target Architecture

**Date:** 2026-12-22 · **Operator:** Saffron (Perch) · Documentation-only; design document, no code written.

Design policy: a small number of clear boundaries, no framework. Three layers — **TypeScript UI layer**, **Tauri command bridge**, **Rust core** — with two external process boundaries (FFmpeg tools, yt-dlp) and one loopback HTTP surface (media server). Everything below is a specification input for implementation, written independently of Glint code (governance report §2).

---

## 0. Layer and process map

```
┌────────────────────────── WebView (TypeScript) ──────────────────────────┐
│  ui/ (views, dom)   player/ (state machine, backends)   home/ (library)  │
│            │ Tauri invoke events                │ fetch (loopback http)  │
├────────────┴─────────────────────────────────────┴───────────────────────┤
│ Rust core: shell · commands · source-resolver · media-server · ffmpeg-mgr │
│            yt-dlp-mgr · metadata · persistence · updater · capabilities   │
└───────┬──────────────────────────────┬───────────────────────────────────┘
        │ child process (args arrays)  │ child process (args arrays)
   ffmpeg / ffprobe              yt-dlp (python or standalone)
```

## 1. Application shell and window management

- **Responsibility:** process lifecycle, window creation/decoration/fullscreen/theatre/PiP state, single-instance enforcement, file-open forwarding, menu/accelerator registration, capability exposure to the UI.
- **Non-responsibilities:** playback logic, media I/O, persistence.
- **Contract:** Tauri window commands + events (`lythora://window/*`); single-instance plugin delivers second-instance file paths as an event.
- **Data in:** file paths (CLI/protocol), user window actions. **Data out:** window state events, open-file requests to the source resolver.
- **Errors:** if window state restore fails, open with defaults (never crash-loop); second-instance with no path → focus existing window.
- **Platform:** Windows custom title bar with overlay drag region and native window controls (see platform report); Linux native decorations initially; macOS deferred but the decoration decision is isolated behind one capability flag.
- **Depends on:** nothing. **Tests:** unit tests for state restore/validation; integration test for single-instance forwarding.

## 2. Playback orchestration and state management

- **Responsibility:** the single source of truth for playback state; command processing (play/pause/seek/rate/volume/track selection); queue/playlist ordering; resume persistence hand-off; error surfacing.
- **Non-responsibilities:** decoding, streaming, DOM manipulation (it emits state; the view renders).
- **Contract:** a reducer-style store: `PlaybackState` in, `PlaybackCommand` in, state + side-effect intents out. Exposed to UI via one subscription point.
- **State model (the core of the design):**

```
SourceState:   Idle | Resolving | Ready(ResolvedSource) | Failed(reason)
LoadState:     Empty | Loading | Loaded(TrackInfo) | Failed(reason)
PlayState:     Stopped | Playing | Paused | Boosting(rate≤2)
Position:      { currentMs, durationMs, bufferedUntilMs }
Selection:     { audioTrackId?, subtitleTrackId?, subtitleMode }
Queue:         { items[], currentIndex }
```

- **Lifecycle:** `open(source)` → resolve (§3) → attach backend (§4) → `load` → `play`. `changeSource` during playback: cancel in-flight work (§4 cancellation), then reopen. `stop` releases backend resources; `pause` preserves position.
- **Async/stale-request handling (explicit):** every open/resolve/load carries a monotonically increasing `requestId`. Any completion whose `requestId` is older than the current one is **dropped silently** — late results from a cancelled open must never mutate state. Promises are wrapped so rejection of a superseded request is a no-op, not an error toast. Cancellation propagates as an `AbortSignal` through resolver and backend calls.
- **Race conditions addressed by design:** double-open (second supersedes first via requestId), seek-during-load (seek commands queue until `Loaded`, then apply once), track switch during pause (selection updates state; backend applies on resume), rapid play/pause (commands are idempotent against current state; no-op transitions dropped).
- **Errors:** resolution failure → `Failed` with user-safe message + retry affordance; backend error → `Failed` + fallback offer if a fallback backend exists.
- **Platform:** none directly (pure TS module). **Depends on:** §3, §4. **Tests:** exhaustive reducer unit tests (every transition + illegal transitions), requestId-staleness tests, queue-ordering tests.

## 3. Media source resolution

- **Responsibility:** turn a user-supplied source (local path, file-drop, YouTube URL) into a `ResolvedSource` the playback backend and media server can consume.
- **Non-responsibilities:** playback, downloading management beyond streaming URLs, auth.
- **Contract:** `resolve(source: SourceInput, signal: AbortSignal): Promise<ResolvedSource>`. `SourceInput = { kind: "file", path } | { kind: "url", url }`. `ResolvedSource = { kind: "local-file", path, displayName } | { kind: "stream-url", url, headers?, displayName, expiresAt? }`.
- **Rules:** local paths validated (existence, extension hint, path traversal safe); URLs validated against an allowlist of schemes and the SSRF rules in the security report; YouTube URLs route to §12 (yt-dlp manager), everything else is rejected with a clear message — no silent proxying.
- **Errors:** typed failure reasons (`UnsupportedSource`, `NotFound`, `Network`, `Cancelled`) so the orchestrator can render distinct UI.
- **Decoupling requirement:** YouTube-specific behaviour lives entirely inside the yt-dlp subsystem (§12) behind this interface. Local-file playback never touches yt-dlp code paths.
- **Tests:** unit tests per source kind, validation edge cases, cancellation.

## 4. Playback backend abstraction

- **Responsibility:** own one concrete playback mechanism behind a narrow interface so the orchestrator is backend-agnostic.
- **Contract:**

```ts
interface PlaybackBackend {
  load(resolved: ResolvedSource, signal): Promise<TrackInfo>;
  play(): void; pause(): void;
  seek(ms: number): void;
  setRate(r: number): void; setVolume(v: number): void; setMuted(m: boolean): void;
  selectAudioTrack?(id: string): void; selectSubtitleTrack?(id: string | null): void;
  on(event: BackendEvent, cb): Unsubscribe;   // timeupdate, ended, error, buffer
  dispose(): void;
}
```

- **Implementations planned:** (1) HTML5 `<video>` backend (MSE-fed where needed, native otherwise); (2) optional external-player backend considered later — **not** in initial scope. One backend ships at a time; the interface exists so the MSE/native decision inside the HTML5 backend can change without touching the orchestrator.
- **MSE feeding:** a dedicated module converts fMP4 segments (from the media server) into `SourceBuffer` appends; it handles append errors, quota management (`removeBuffered` on overrun), and aborts cleanly.
- **Errors:** backend errors surface as `BackendError{code, retryable}`; the orchestrator decides fallback/retry.
- **Platform:** MSE availability differs per webview (the Linux gate); capability detection (§11) selects the feeding strategy.
- **Tests:** interface-conformance suite run against every backend; MSE append/quota unit tests with mocked SourceBuffers.

## 5. Media server and local streaming

- **Responsibility:** serve local files and resolved stream content over loopback HTTP with byte-range support, so the webview can seek inside large files and feed MSE.
- **Non-responsibilities:** transcoding, business logic, auth beyond the token model.
- **Contract:** `GET /stream/:id` with `Range` support; streams registered per open request, returning opaque IDs (no raw filesystem paths on the wire). `DELETE /stream/:id` on close. Server binds **127.0.0.1 only**, port 0 (ephemeral), per-run random token required as a query/header credential; requests without the token get 404 (not 403 — don't confirm existence).
- **Data in:** registration requests from Rust core (path + display name + token). **Data out:** HTTP byte ranges to the webview.
- **Errors:** malformed ranges → 416; missing stream → 404; IO error → 500 + log without leaking full paths beyond localhost boundary (logs keep paths; user-facing errors don't).
- **Platform:** none (pure Rust + axum). **Depends on:** nothing; consumed by §3/§4. **Tests:** range semantics table tests, token enforcement, concurrent-stream tests, cleanup-on-drop tests.

## 6. FFmpeg process management

- **Responsibility:** locate, launch, and supervise ffmpeg/ffprobe as child processes; expose structured results; never interpret media in-process.
- **Non-responsibilities:** playback, streaming, YouTube handling.
- **Contract:** `FfmpegManager` with `probe(path) -> MediaMetadata`, `extractSubtitle(path, trackIndex, signal) -> SubtitleFile`, `frame(path, atMs, signal) -> ImageData` (thumbnail/preview), `transcodeSegment(...)` where MSE feeding needs it. All invocations: **argument arrays, no shell**, timeouts, stdout/stderr size caps, kill-on-cancel.
- **Discovery:** configured resource-dir layout (Lythora-owned); verification of presence + executability at startup; missing tools → degraded-mode capability flags, not crash.
- **Errors:** typed (`ToolMissing`, `NonZeroExit{code, stderrTail}`, `Timeout`, `Cancelled`); stderr tails sanitized before logging.
- **Platform:** Windows process creation flags (no window), POSIX signal handling; path handling per OS.
- **Depends on:** nothing. **Tests:** argument-construction unit tests, timeout/cancel tests with fake executables, discovery matrix tests.

## 7. Media metadata and track discovery

- **Responsibility:** parse ffprobe JSON into Lythora's `MediaMetadata` (duration, streams, codecs, titles/languages); decide native-vs-transcode need; choose subtitle/audio track lists.
- **Contract:** pure functions over probe output + a small policy table (codec/container → playable-natively matrix informed by capability detection §11).
- **Errors:** unparseable probe → typed `ProbeFailed`; unknown codec → "transcode needed or unsupported" verdict, never a guess.
- **Platform:** capability-aware (same file may be native on one platform, transcode on another).
- **Depends on:** §6 (input), §11 (policy input). **Tests:** golden probe fixtures (Lythora-generated), decision-table tests.

## 8. Subtitle management

- **Responsibility:** discover sidecar/embedded subtitles, extract embedded via §6, convert to WebVTT for the HTML5 backend, manage selection and basic rendering settings.
- **Contract:** `listSubtitles(media)`, `select(id)`, `currentCues()`; extraction cached per (file-hash, track) in the app data dir.
- **Errors:** extraction failure → track marked unavailable with reason; VTT conversion failure → fall back to native rendering if the backend supports the source format.
- **Depends on:** §6, §7. **Tests:** SRT/ASS→VTT conversion tests, cache key tests, sidecar-matching tests.

## 9. Home / library experience

- **Responsibility:** manage library folders, scan for media, present the home experience (continue-watching, recent, folders, search), thumbnails, and navigation into playback.
- **Non-responsibilities:** playback itself (it emits `open(source)` requests).
- **Contract:** Rust side: folder registry + scanner (walk, media-extension filter, size/mtime metadata, thumbnail cache with invalidation by mtime/size). TS side: view models composed from scan + persistence data.
- **Performance rules:** scanning is incremental and cancellable; thumbnail generation is lazy and bounded (concurrency cap); large folders never block the UI thread.
- **Errors:** folder removed/renamed → marked missing, user can remove; scan errors per-folder, never fatal.
- **Depends on:** §10 (registry/settings), §6 (thumbnails). **Tests:** scanner tests on generated fixture trees, thumbnail cache tests, search/filter unit tests.

## 10. Persistence and settings

- **Responsibility:** all durable state: settings, library registry, resume positions, watch history, tags, subtitle cache metadata. One store, versioned schema, atomic writes.
- **Contract:** `Store` trait with typed accessors; SQLite (see security/persistence report §DB) with a schema-version table and forward-only migrations; corrupt-state recovery per that report.
- **Data in:** commands from all subsystems. **Data out:** typed reads.
- **Non-responsibilities:** UI, media I/O.
- **Platform:** data dir via Tauri path API (OS-appropriate); no hardcoded paths.
- **Depends on:** nothing. **Tests:** migration tests (each version step), recovery tests (truncated/foreign DB), concurrency tests.

## 11. Platform capability detection

- **Responsibility:** one module answering "what can this runtime do": MSE support quality, native codec hints, PiP availability, decoration mode, FFmpeg tool presence.
- **Contract:** `Capabilities` struct computed once at startup (plus cheap re-probes), exposed to both TS (via command) and Rust (internal policy §7).
- **Rules:** conservative defaults — unknown ⇒ assume least capable, fall back gracefully (native playback → transcode path → clear unsupported message). No distro whitelists; behaviour is probed, not guessed.
- **Depends on:** nothing; feeds §4, §7, §9. **Tests:** each probe in isolation with mocked environment.

## 12. External source integration (yt-dlp)

- **Responsibility:** resolve YouTube (and future allowlisted) URLs to streamable formats via a managed, version-pinned yt-dlp sidecar; manage its updates independently of the app.
- **Non-responsibilities:** playback (returns URLs to §3), SponsorBlock logic (separate module consuming its output), any DRM/cookie/credential handling (prohibited).
- **Contract:** `YtDlpManager.resolve(url, signal) -> ResolvedSource(stream-url)`, `health()`, `updateCheck() -> UpdateInfo` (manual/ user-confirmed apply only; never auto-update at startup). Health check at startup: run `--version`-equivalent with timeout; failure → YouTube features degrade with a clear message, local playback unaffected.
- **Update lifecycle:** pinned version in the app bundle; update manifest checked from Lythora's own release channel; download verified (checksum + signature per security report); applied on user action; rollback = keep previous version until success.
- **SponsorBlock:** separate module; manual-skip UI by default, auto-skip opt-in setting; no segments fetched unless the user enables YouTube enhancement.
- **Errors:** typed (`YtDlpMissing`, `ResolveFailed{reason}`, `Timeout`); user-facing messages never include raw stderr dumps.
- **Platform:** sidecar invocation differs (bundled binary vs python); discovery via capability module.
- **Depends on:** §3 (interface), §6-style process management patterns (shared module, separate manager), §13 (update channel reuse). **Tests:** resolution contract tests against a stub yt-dlp, health/timeout tests, update-verification tests.

## 13. Update and release infrastructure

- **Responsibility:** check for Lythora updates from Lythora's own endpoint, verify signatures (new keypair), stage and apply updates; publish signed release artifacts.
- **Non-responsibilities:** yt-dlp updates (reuse the verification machinery, separate lifecycle).
- **Contract:** Tauri updater plugin against `https://github.com/Emne-Eiji/Lythora/releases` (or equivalent Lythora channel) with a **fresh minisign keypair generated at first release**; key rotation documented.
- **Security:** see security report §7.
- **Tests:** manifest-validation tests (reject malformed/hostile manifests), signature-failure tests.

## 14. Cross-cutting rules

- All inter-subsystem calls that can be long-running take an `AbortSignal`/cancel token.
- All process launches use argument arrays; no shell interpolation anywhere (security report §5).
- Every user-facing error maps to a typed reason with a recovery affordance; raw internals go to logs only.
- No subsystem imports another's internals: dependencies are on the contracts above only.