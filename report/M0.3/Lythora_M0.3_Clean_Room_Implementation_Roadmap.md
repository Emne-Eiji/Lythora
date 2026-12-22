# Lythora M0.3 — Clean-Room Implementation Roadmap

**Date:** 2026-12-22 · **Operator:** Saffron (Perch) · Planning document; no implementation authorized or performed.

## 1. Strategy statement

The M0.3 inventory shows the clean-room scope is effectively the entire application: 255 of 261 tracked files are inherited or derived Glint material. The practical strategy is therefore **not** surgical removal from the current tree, but **re-scaffolding**: build a new Lythora application from independently written specifications on the same toolchain (Tauri 2 + Vite + TypeScript + Vitest + Rust), retaining only:

- the 5 Lythora-authored documents (`README.md`, `NOTICE`, `PROVENANCE.md`, `LICENSES/MIT-Upstream.txt`, `LICENSE` pending owner decision),
- the third-party dependency set (re-resolved fresh, not copied lockfiles),
- the FFmpeg binary provenance data (rewritten as a fresh document),
- product behaviour and platform decisions as *specification inputs* (Glint used only as a high-level behavioural reference, per clean-room rule 3).

The existing `main` tree stays frozen as the reference until the replacement passes acceptance; the owner decides when and how to swap (fresh repository history vs. replacing the tree on `main` — owner decision, deferred).

## 2. Clean-room process rules (for every workstream)

1. **Spec first.** Each subsystem gets a Lythora-written specification (behaviour, interfaces, acceptance criteria) authored *before* code, derived from product requirements and platform documentation — never from reading Glint's implementation. Glint may be *run* and observed (behavioural reference); its source is not a spec input.
2. **Independent authorship.** Code written from the spec, not translated/renamed from Glint. No copy-paste of Glint functions, tests, comments, or identifiers.
3. **Provenance records.** Every new file carries (in a provenance ledger, not necessarily per-file headers): author, date, spec reference, external sources consulted (docs URLs). The ledger lives in `report/` or a `PROVENANCE` section, updated per milestone.
4. **Third-party separation.** Dependencies come from crates.io/npm with declared licences; obligations recorded in a fresh `THIRD_PARTY_NOTICES.md`.
5. **No scope creep.** Features are implemented only where the spec lists them; the star prompt and Store packaging are explicitly deferrable.

## 3. Workstreams and sequence

| Phase | Workstream | Content | Complexity | Depends on |
|---|---|---|---|---|
| P0 | Owner decisions | Identity names (Tauri id, Store), LICENSE line, star-prompt keep/drop, Store deferral, git strategy for the swap | — (blocking) | — |
| P1 | Scaffold | Fresh repo layout, toolchain configs from official templates, `lythora` crate/package names, CI skeleton, fresh CONTRIBUTING/CoC/SECURITY docs, provenance ledger | Low | P0 |
| P2 | Persistence + shortcuts + app shell data layer | `lythora.*` storage keys, fresh schemas, no Glint/Lumen migration | Low-Med | P1 |
| P3 | Media server (Rust) | Range serving, sidecar discovery, single-instance forwarding, loopback tokens — from axum/Tauri docs | Med-High | P1 |
| P4 | Playback core | Backend seam, HTML5 backend, controller state machine, resume/rate/playlist behaviour — from MDN/W3C specs | High | P3 |
| P5 | FFmpeg integration | Fresh orchestration + fetch script; retain pinned 9.0.2 binaries and LGPL obligations; fresh build doc | Medium | P3 |
| P6 | Subtitles/tracks/EQ | SRT/VTT handling, track selection, EQ — fresh specs | Medium | P4, P5 |
| P7 | Home/library | Folder scanning, continue-watching, search, tags, subfolder grouping, thumbnails — the largest UI surface; Agil-layer question dissolves | High | P3, P2 |
| P8 | Linux native gate | **Required:** WebKitGTK fMP4/MSE compatibility prototype on Linux (owner's standing gate; not silently dropped). Risk item | High (within platform work) | P4 |
| P9 | Updater | New minisign keypair, Lythora release channel, update UI | Medium | P1, P10 |
| P10 | Packaging/CI | Windows installers first; Store packaging deferred pending owner decision; macOS only after a genuine native Linux release | Medium | P1–P7 |
| P11 | Identity/brand | New icon set (independent design), favicon, screenshots, README/NOTICE/PROVENANCE rewrite, changelog start | Medium | P7 |
| P12 | Acceptance + swap | Full test suite green, behavioural acceptance vs. spec, provenance ledger complete, then owner-approved tree/history swap and (separately) the Q1 distribution gate decision | — | all |

Sequencing notes: P2–P7 can partially parallelize once P1 lands; P8 is the schedule risk and should start its prototype as soon as P4 exposes an MSE-feeding path, not wait for P7. Platform priority is preserved: **Windows first, then Linux, then macOS** — no macOS work before a genuine native Linux release.

## 4. Testing and acceptance per workstream

- Every workstream ships its own tests written against its spec (fresh fixtures with recorded generation).
- Global acceptance: `npm run lint && npm run format:check && npm test && npm run test:rust` green on a clean checkout; zero occurrences of `glint`/`lumen`/`Adham` outside historical provenance documents; dependency licence audit re-run with tooling (closes the M0.3 pending item); behavioural checklist signed off against the product spec.
- Distribution remains **blocked** until (a) clean-room transition completes and (b) the owner separately clears the publication gate — the M0.2 Q1 outcome is unaffected by this roadmap.

## 5. What is deliberately NOT in the roadmap

- No reuse, port, or rename of any current tracked source file.
- No migration of Glint/Lumen user data (owner decision).
- No reuse of Glint's updater endpoint or signing key.
- No copying of Glint tests, fixtures, docs text, or asset files.
- No feature expansion beyond the spec (star prompt, Store, playlists beyond specified behaviour are opt-in decisions).

## 6. Open questions for the owner

1. Git strategy for the swap: fresh orphan-history repository (cleanest provenance story) vs. replacing the tree on `main` (keeps one history but the inherited commit stays in it).
2. Store packaging: defer entirely, or budget the Partner Center identity now.
3. Star prompt: keep (fresh implementation) or drop.
4. Timeline expectations per phase — the plan orders work but does not estimate calendar time.