# M1 Linux WebKitGTK MSE gate — readiness (M0.6 status)

The M-L1 gate is the highest early technical risk (M0.4 Platform and
Compatibility Strategy, section 2). It is **not** started by M0.6 and
its acceptance criteria have **not** been executed. This note records
readiness only.

## Known

- WebKitGTK on Ubuntu 24.04 (LTS) and Fedora (current) brackets the
  realistic WebKitGTK version range; those two are the accepted
  initial Linux matrix.
- The gate measures playback behaviour: `isTypeSupported` for fMP4
  codec pairs, segment append without quota spirals, >= 60 s
  playback without stalling, mid-stream seeks within 2 s in >= 90%
  of 20 scripted attempts, pause/resume and rate changes without
  audio/video desync over 5 minutes, and no webview crashes across
  10 open/close cycles.
- Compile or launch alone is explicitly not a pass. If MSE feeding
  fails on a target, the pre-decided fallback is FFmpeg-transcode
  feeding via the same media server.

## Not verified / blockers

- No Ubuntu 24.04 or Fedora test environment was available in the
  M0.6 build environment (Windows host). The CI Linux runner
  (ubuntu-24.04) proves compilation and packaging only.
- The M-L1 prototype needs a scratch Tauri 2 project plus known-good
  fMP4 test files (H.264+AAC and VP9+Opus) generated with the
  project's own FFmpeg build. No FFmpeg build exists yet.
- A Fedora runner/container is not wired into CI yet.

## Next concrete experiment

Stand up a scratch Tauri 2 prototype (not in this tree) on an
Ubuntu 24.04 and a Fedora environment, generate the two fMP4 files,
and run the scripted append/seek/pause-resume sequence from the
platform report, recording WebKitGTK versions and pass/fail per
criterion. M1 remains the immediate parallel follow-up after the
bootstrap; it is not deferred until M8 or M9.
