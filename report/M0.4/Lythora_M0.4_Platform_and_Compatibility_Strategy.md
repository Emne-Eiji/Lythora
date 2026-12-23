# Lythora M0.4 — Platform and Compatibility Strategy

**Date:** 2026-12-22 · **Operator:** Saffron (Perch) · Documentation-only.

Priority (owner-approved, unchanged): **Windows first → Linux second → macOS third.** Linux must be genuinely supported and released before macOS. The WebKitGTK fMP4/MSE compatibility check is a mandatory release gate and an **early** technical validation milestone.

---

## 1. Windows (first target)

**Desktop integration.**
- Tauri 2 on WebView2 (evergreen runtime; ship the bootstrapper in the installer as Glint-era Tauri apps do — it is a Microsoft-distributed runtime under its own terms).
- **Custom title bar:** client-side decorations with a drag region, native-style window controls (minimize/maximize/close) drawn by Lythora, respecting Windows light/dark mode and accent colour. Overlay scrollbar behaviour per Windows 10/11 conventions.
- **Keyboard:** standard Win32 conventions (Alt+F4 close, F11 fullscreen, Alt+Enter-style fullscreen toggle is our choice — documented in the shortcut spec); no swallowing of system keys.
- **File associations:** register the app for common video extensions via the installer (per-user install preferred; machine-wide optional); single-instance forwarding of opened files.
- **Playback:** WebView2 exposes MSE fully; the fMP4 feeding path is the primary strategy. FFmpeg sidecars for probe/transcode/subtitle extraction.

**Packaging and release.**
- NSIS or WiX installer (decision at implementation: NSIS via Tauri's default bundler unless a requirement pushes to WiX — default first, revisit only on evidence).
- Code signing: decision deferred to first release (signing certificate is a cost decision — flagged as a candidate owner input at that milestone, not now). Unsigned builds remain installable with SmartScreen friction; document it.
- Release artifacts: installer + portable exe, SHA-256 checksums, signed update manifest (fresh keypair).
- **Windows gate:** full feature set green on Windows 10 22H2+ and Windows 11 (both light/dark, both x64; ARM64 optional later).

## 2. Linux (second target, first-class)

**Distribution matrix (initial):** Ubuntu 24.04 (LTS, WebKitGTK 2.4x) and Fedora (current, newest WebKitGTK). These two bracket the realistic WebKitGTK version range. Other distros: best-effort, not claimed.

**Native window decorations initially.** Client-side decorations are deferred; no reason to spend gate time on them. Flatpak **deferred** unless a concrete requirement reopens it (it would change the FFmpeg bundling story and sandbox permissions).

**Runtime capability detection (mandatory design, architecture §11):**
- Probe MSE support and `MediaSource.isTypeSupported` for the fMP4 codecs in use; probe native `<video>` codec playback for the same set; probe PiP availability.
- **Conservative fallback chain:** native playback where supported → fMP4/MSE feeding → FFmpeg-transcode feeding → clear "format not supported on this system" message with the offending codec named. Never a silent black screen.
- **GStreamer:** Tauri on Linux uses GStreamer for some media-adjacent paths; detect presence, degrade gracefully, never hard-require a plugin set we don't ship.
- **Codecs:** never assume distro codec packs; the FFmpeg sidecar is the codec floor, WebView2/WebKit native decode is the fast path.

**The WebKitGTK fMP4/MSE prototype — early milestone (M-L1 in the roadmap).**

Smallest useful prototype:
1. A minimal Tauri 2 app (scratch project, not the Lythora tree) on Ubuntu 24.04 and a Fedora container/VM.
2. Generate two known-good fMP4 test files (H.264+AAC and VP9+Opus) with the project's own FFmpeg build.
3. In the webview: create a `SourceBuffer`, append segments fetched over loopback HTTP (same pattern as the real media server), play, seek mid-stream, resume after pause.
4. Repeat with the WebKitGTK version each distro ships; record versions.

**Pass/fail criteria (all must hold to pass):**
- `isTypeSupported` reports true for the tested fMP4 codec pairs **or** the append-and-play path works despite the report (probe beats spec sheets).
- Segments append without `QuotaExceededError` spirals; playback runs ≥60 s without stalling.
- Mid-stream seek (±30 s jumps) recovers within 2 s in ≥90% of attempts over 20 scripted seeks.
- Pause/resume and rate changes (0.5×–2×) do not desync audio/video over a 5-minute sample.
- No crash of the webview process across 10 open/close cycles.

**A successful compile or app launch is explicitly not a pass.** The gate is playback behaviour, measured.

**Failure branch (pre-decided, so the gate isn't a surprise):** if MSE feeding fails on a target, that platform's fallback is FFmpeg-transcode-to-progressively-playable formats via the same media server (slower seek, larger disk footprint) — this keeps the release unblocked while the MSE issue is investigated. The gate result decides which path is primary per distro, not whether Lythora ships.

**Linux gate:** prototype pass + full feature set green on Ubuntu 24.04 and Fedora, native playback or documented fallback working for every supported format.

## 3. macOS (third; respect now, implement later)

No macOS-specific work until the Linux release gate is passed (owner rule). Architectural requirements respected **now** so macOS is a port, not a rewrite:

- Backend abstraction (§4) has no Windows assumptions; the MSE/native decision is per-capability, and Safari/WebKit on macOS supports MSE — expect the same feeding path.
- No OS-specific code outside the capability module and the shell's decoration/association layer.
- Packaging considerations noted for later: `.app`/`.dmg`, notarization (Apple developer account = cost decision, owner input at that milestone), Gatekeeper implications of unsigned builds.
- Menu bar conventions and media keys will need a macOS pass; the shortcut system is declarative enough to accommodate it.

**No universal-compatibility claims** for Linux or macOS anywhere in docs or UI copy.

## 4. Platform summary table

| Concern | Windows | Linux | macOS |
|---|---|---|---|
| WebView | WebView2 (evergreen) | WebKitGTK (distro version; detect) | WKWebView (later) |
| Decorations | custom title bar | native (initial) | native (later) |
| MSE path | primary | **gate: prototype M-L1** | expected same as Linux |
| Fallback | transcode feed | transcode feed (pre-decided) | TBC at port time |
| Packaging | NSIS/WiX + checksums | deb/rpm or AppImage (decide at milestone; default: Tauri bundler output) | dmg + notarization (later) |
| Signing | deferred (cost decision) | none required initially | required (later) |