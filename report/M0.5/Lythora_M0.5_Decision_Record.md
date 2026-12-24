# Lythora M0.5 — Decision Record

**Date:** 2026-12-23 · **Operator:** Saffron (Perch) · Consolidates M0.5 decisions. Documentation-only.

Classification key: **[OWNER]** owner-approved · **[TECH]** technical decision under existing owner-approved constraints · **[RECOMMEND]** recommendation still requiring owner approval · **[DEFERRED]** deferred decision.

## 1. Binding owner decisions (restated, unchanged)

**[OWNER]** Product name Lythora. Independent implementation; no reuse of inherited Glint source or uncertain-provenance material. MIT licence for Lythora-authored code. Windows → Linux → macOS priority; Linux released before macOS; Linux WebKitGTK fMP4/MSE validation is an early mandatory milestone. No telemetry/ads/tracking/intrusive monetisation. Minimalist scope per M0.4. Rates 0.25×–4×; hold-Space boost capped at 2×. No Glint/Lumen data migration. New Lythora identity, updater endpoint, and signing key. MPL-2.0 and LGPL-2.1-or-later acceptable with verified obligations; GPL/AGPL need explicit owner approval; unknown/incompatible licences not approved. `review` stays documentation-only. No inherited application history pushed to the application branch.

## 2. Git strategy

**[OWNER]** The fresh orphan `app` branch strategy (M0.4 Git and Repository Strategy §2) is **approved**. It is recorded here; the branch is **not** created in M0.5, and no Git history is altered by this assignment.

## 3. Playback-rate semantics (Workstream A)

**[TECH]** Three-field model (`selectedRate`, `boostActive`, derived `effectiveRate`) with the exact calculation and ten-case contract in the Playback-Rate Contract report. Boost formula: `boostActive ? min(2.0, max(selectedRate, 1.0)) : selectedRate` — boost never slows playback below the selected rate and never overwrites `selectedRate`. Blur, stop, and source-change force boost off; pause retains it. This implements the owner's 2× cap without reopening it; no second boost feature exists.

## 4. Remote-stream architecture (Workstream B)

**[TECH]** Rust loopback media server **proxies** all remote streams; the WebView never contacts remote URLs directly. Header credential (not query token), 127.0.0.1 + ephemeral port, per-run secret, Origin allowlist, per-hop redirect validation against loopback/private/link-local after DNS, 5-hop cap, explicit timeouts, expiring-URL refresh under a stable streamId, requestId-bound registration with guaranteed cleanup. Full contract and test list in the Remote-Stream report.

## 5. Linux M-L1 acceptance and fallback (Workstream C)

**[TECH]** Two independently testable tracks (WebKitGTK MSE; FFmpeg transcode fallback through the same media-server architecture), measurable per-criterion thresholds on the initial hardware class, explicit release rule: compile/launch is not a pass; MSE need not pass if the fallback is verified; every claimed format needs ≥1 verified path per target (Ubuntu 24.04, Fedora); support claims are per format per target, never per internal path; no universal Linux claim. Targets are acceptance targets, not achieved results.

## 6. FFmpeg / yt-dlp verification (Workstream D)

**[TECH]** Four FFmpeg distribution situations separated with distinct obligations; Lythora ships its own separately-executed builds with a seven-item evidence regime (version/revision, build manifest, notices, source availability, build instructions/patches, replacement-rights documentation, GPL/non-free component audit in CI). Separate-process execution is **not** assumed to settle LGPL compliance. yt-dlp: pinned version + full bundled-dependency licence inventory + own-CI build provenance + checksum-verified user-confirmed updates; top-level Unlicense alone is insufficient. General adoption record expanded to eight fields; CI licence audit gates releases.

## 7. Inherited licence-file disposition (Workstream E)

**[TECH]** Final-tree decisions: `LICENSE` retained with copyright line rewritten to Lythora at completion; `LICENSES/MIT-Upstream.txt` **removed** (no legitimate remaining function once no inherited code ships); `NOTICE` and `PROVENANCE.md` retained as documents but rewritten for the clean-room state; `THIRD_PARTY_NOTICES.md` regenerated from the dependency ledger; historical Glint detail lives in `report/` only. Execution deferred to clean-room completion (application tree not touched now).

**[DEFERRED]** Exact copyright-holder string for `LICENSE` (individual vs project entity) — owner input needed at completion, not before.

## 8. Clean-room boundary (Workstream F)

**[TECH]** Prospective boundary per the Clean-Room Implementation Boundary report: historical audit inspection of Glint source is acknowledged as part of the record; implementation agents work only from approved specs, public documentation, and dependency records; product observations become behaviour/acceptance criteria, never implementation instructions; provenance ledger mandatory; pre-acceptance gates include blob-disjointness, similarity review, identity sweep, and dependency check. Standard wording: "independently implemented replacement with documented provenance controls." No legal clean-room guarantee claimed.

## 9. Deferred / future owner inputs (not blockers)

- **[DEFERRED]** Code-signing certificate budget — at first Windows release milestone.
- **[DEFERRED]** Apple developer account — at macOS milestone (after Linux gate).
- **[DEFERRED]** Store packaging — deferred indefinitely unless revived.
- **[DEFERRED]** `LICENSE` copyright-holder string — at clean-room completion.
- **[RECOMMEND]** At application-branch publication time: owner chooses whether `app` is pushed as-is or renamed `main`, and whether GitHub's default branch switches from `review` (owner choice; recorded in M0.4 Git strategy §5).

## 10. Explicitly not decided here

No implementation started. No branch created. No dependency adopted. No file deleted or edited in the application tree. Nothing in this record authorizes M0 implementation; the owner reviews M0.5 first.