# Lythora M0.4 — Product Scope and Feature Boundaries

**Date:** 2026-12-22 · **Operator:** Saffron (Perch) · Documentation-only.

Product direction (owner-approved): minimalist desktop video player. No telemetry, advertising, tracking, or intrusive monetisation. No feature-heavy media-centre ambitions. Features exist because the spec says so, not because a reference product has them.

---

## 1. Essential capabilities (in initial implementation scope)

| Capability | Notes |
|---|---|
| Play / pause | Core; Space and UI control |
| Timeline and seeking | Including hover-scrub behaviour |
| Hover preview | Where supported (preview frames via FFmpeg where native preview isn't available) |
| Volume and mute | Persisted per session/app settings |
| Playback speeds 0.25×–4× | Full range via controls |
| Previous / next | Queue navigation |
| Subtitle and audio track selection | Sidecar + embedded |
| Fullscreen and theatre mode | Two distinct view states |
| Picture-in-picture | Where the platform supports it (capability-gated; hidden otherwise, never broken) |
| Keyboard shortcuts | Declarative set, documented in-app |
| Home and refresh | Library home, rescan action |
| **Hold-Space speed boost** | **Retained at the approved cap: maximum 2× while held** (existing owner decision; do not raise) |

## 2. Contextual future candidates (documented, NOT in scope now)

Listed so future requests are evaluated against a known list instead of improvised:

- Chapters
- Subtitle synchronisation (offset controls)
- Audio delay
- A-B repeat
- Frame-by-frame navigation
- Screenshots
- Shuffle and repeat modes
- Resume and bookmarks (note: basic resume-to-last-position is part of persistence design, but a bookmark *feature* is not)
- SponsorBlock controls (gated behind the YouTube architecture; manual-skip default)

Each candidate requires its own spec and owner go-ahead before implementation. None is implied by anything in this report.

## 3. Explicit scope restrictions (standing)

- **Equalizer:** no expansion beyond a basic preset set if any ships at all; no parametric editor, no device routing, no processing chains.
- **No complex audio-device routing/processing interfaces.**
- **No extensive video filter interfaces.**
- **No plugin ecosystem.** Third-party extension points are out of scope; this also keeps the security surface small.
- **No advanced media-library dashboards.** The home screen is a player's home, not a media server admin panel: folders, continue-watching, search, thumbnails.
- **Do not add features merely because Glint contains them.** Every feature traces to this report's scope list or a future-candidate approval.

## 4. Feature-claim discipline

Documentation, UI copy, and release notes may only claim features and platform support that are implemented and verified on a gated platform. "Supports Linux" means the Linux gate passed, not that it compiles. Version announcements follow the verification record.

## 5. Scope-control mechanism

Any proposal that would add a feature not in §1 or §2 must be routed to the owner with: what it adds, why it's needed, and what it costs in scope/risk. Agents implement specs, not wishlist drift.