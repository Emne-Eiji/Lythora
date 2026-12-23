# Lythora M0.4 — Implementation Roadmap

**Date:** 2026-12-22 · **Operator:** Saffron (Perch) · Documentation-only. Dependency-aware sequencing so each milestone is a bounded agent assignment with measurable acceptance criteria.

Principles: the highest technical risk (Linux WebKitGTK MSE) is validated **early**, in parallel with Windows work, even though Windows is the first release target. No milestone depends on reading Glint code (governance report). Every milestone ends with tests green and a provenance-ledger entry.

---

## Milestone map

| ID | Milestone | Deliverable | Prereq | Parallel with |
|---|---|---|---|---|
| M0 | Repo + toolchain bootstrap | Clean application branch (per git strategy), toolchain pinned, CI skeleton, licence audit running, provenance ledger created | owner approval of git strategy | — |
| M1 | Linux MSE prototype gate | The M-L1 prototype from the platform report, run on Ubuntu 24.04 + Fedora, pass/fail recorded | M0 (scratch project only; can start immediately after M0) | M2–M4 |
| M2 | Core shell + persistence | App window, single instance, SQLite store with migrations + recovery, settings, capability detection module | M0 | M1, M3 |
| M3 | Media server + FFmpeg manager | Loopback range server (token, 404 semantics), FFmpeg discovery/launch/supervision, probe parsing | M0 | M1, M2, M4 |
| M4 | Playback core | State machine (requestId/cancellation design), HTML5 backend, MSE feeding module, essential controls, shortcuts, resume | M2, M3 | M1 |
| M5 | Subtitles + tracks | Sidecar/embedded discovery, extraction, VTT conversion, selection UI | M4 | — |
| M6 | Home / library | Folder registry, scanner, thumbnails, home view, search | M2, M3 | M4, M5 |
| M7 | YouTube integration | yt-dlp sidecar management, resolver wiring, health checks, update lifecycle, SponsorBlock module (manual default) | M3, M4 | M5, M6 |
| M8 | Windows packaging + release candidate | Installer, associations, custom title bar polish, signed update manifest design, Windows gate run | M4–M7 | M1 result review |
| M9 | Linux packaging + gate | Ubuntu 24.04 + Fedora builds, capability fallbacks verified, **Linux release gate** (MSE result from M1 applied) | M8 quality bar, M1 | — |
| M10 | Update infrastructure live | Fresh keypair, updater endpoint, verify/stage/apply flow, release pipeline | M8 | — |
| M11 | macOS port (only after M9 passes) | Port + notarization plan | M9 | — |

## Critical technical risks and their early validation

1. **Linux WebKitGTK MSE (highest).** Validated at M1, before any Lythora product code exists. Pass → MSE feeding is the primary Linux path. Fail → pre-decided FFmpeg-transcode fallback becomes primary on that distro; the release is not blocked (platform report §2 failure branch).
2. **MSE feeding stability (quota/appends).** M4 includes explicit quota-management tests; risk contained by the backend abstraction.
3. **yt-dlp volatility.** Contained by pinned version + independent update lifecycle + health checks; YouTube features degrade gracefully.
4. **State-machine races.** Designed-for (requestId staleness, cancellation) and test-heavy in M4; this is where most playback bugs would live, so it gets the densest test budget.
5. **Store corruption.** Recovery designed and tested in M2, not retrofitted.

## Validation and acceptance criteria per milestone (abridged; full criteria in each assignment brief)

- **M0:** clean checkout builds; CI green; licence audit reports zero unapproved deps; ledger exists.
- **M1:** the five pass/fail criteria from the platform report, recorded with WebKitGTK versions per distro.
- **M2:** window lifecycle tests, single-instance forwarding test, migration tests from each schema version, corrupt-DB recovery test.
- **M3:** range-semantics table tests, token enforcement, timeout/kill tests, probe fixture tests.
- **M4:** reducer transition coverage incl. illegal transitions, requestId-staleness tests, 60-minute scripted playback session without state drift.
- **M5:** conversion tests (SRT/ASS→VTT), cache tests, sidecar matching.
- **M6:** scanner tests on generated trees, incremental-scan cancellation, thumbnail cache invalidation.
- **M7:** contract tests against stub yt-dlp, health/timeout tests, update-verification + rollback tests, SponsorBlock default-off test.
- **M8:** Windows gate: full essential-feature checklist on Win10 22H2 + Win11, light/dark.
- **M9:** Linux gate: essential-feature checklist on Ubuntu 24.04 + Fedora with the M1-validated playback path; no universal-compat claims.
- **M10:** hostile-manifest rejection tests; signature-failure tests; end-to-end update on a test channel.
- **M11:** macOS gate defined at that time.

## Sequencing rules

- M1 starts as soon as M0 lands — it is a scratch project and the schedule's critical path is *knowledge*, not code.
- M2/M3 are independent of each other and of M1; both must precede M4.
- M5/M6/M7 can overlap after M4; M7 additionally needs M3's process-management patterns.
- Packaging (M8) waits for feature completeness of the essential scope; it is not a late discovery phase.
- **M9 cannot start until M1's result is known and M8's quality bar is met. M11 cannot start until M9 passes** (owner rule).

## What is deliberately not scheduled

Star/rate prompts, Store packaging, chapters, and every §2 future candidate from the scope report. They re-enter only via owner go-ahead.