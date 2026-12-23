# Lythora M0.4 — M0.3 Findings Review and Reconciliation

**Date:** 2026-12-22 · **Operator:** Saffron (Perch) · Documentation-only; nothing modified. Supersedes the M0.3 accounting tables where they conflict.

## 1. Purpose

The M0.3 reports contain an internal accounting inconsistency: §1 stated Category A=253 / B=3 / C=5, while §7 stated 224 byte-identical + 34 derived + 3 Lythora-authored. M0.4 re-measured the underlying evidence and produces one partition of the 261 tracked files, each file in exactly one class.

## 2. Re-verified evidence (fresh commands, 2026-12-22)

- `%TEMP%\identical.txt`: **224 lines** (Lythora path ≤ Glint-blob matches) confirmed.
- `%TEMP%\prov.txt` (first-add author): **Adham Yasser 256, Agil 2, not-in-Glint 3** (`NOTICE`, `PROVENANCE.md`, `LICENSES/MIT-Upstream.txt`) confirmed.
- Blob hashes: Lythora `LICENSE` = Glint `main:LICENSE` = `LICENSES/MIT-Upstream.txt`, all `0367dca4…`: the **standard MIT licence text**. M0.3 wrongly listed `LICENSE` among "Lythora-authored" files; it is licence text, not authored expression.
- `docs/alternativeto-badge.svg` and `docs/glint-promo.gif` **are** in the 224 (byte-identical to Glint copies). `src-tauri/licenses/FFmpeg-LGPL-2.1.txt` and `FFmpeg-BUILD.txt` are also byte-identical to Glint copies.
- `docs/ms-store-badge-dark.svg`, `README.md`, `THIRD_PARTY_NOTICES.md`, `package.json`, `src-tauri/Cargo.toml`, `public/favicon.svg` are **not** in the 224.

## 3. Authorship totals — what they prove

First-add author (256/2/3) records which commit in the Glint clone first introduced each path. It is provenance evidence only: the 73 baseline paths were imported in a single commit whose real authors are unknown (M0.2: origin unrecoverable), and git authorship is not copyright authorship or a licence grant. These totals are retained as an evidence layer, never as a classification criterion.

## 4. Definitive partition of 261 tracked files

| # | Class | Count | Members / definition | Disposition |
|---|---|---|---|---|
| 1 | Byte-identical to a Glint blob | **224** | Everything in `identical.txt`, including both FFmpeg licence/build docs, `glint-promo.gif`, `alternativeto-badge.svg`, `store/README.md` | Remove; independently replace (clean-room decision stands). Exception: the two FFmpeg licence texts are standard third-party licence documents — their *content* is retained as third-party notices in the rebuild, the files are not "Glint implementation" |
| 2 | Modified or derived inherited material | **30** | 28 regenerated `Square44x44Logo.targetsize-*.png` (Glint script + Glint SVG input); `package.json`, `src-tauri/Cargo.toml` (Glint manifests, field-edited); `public/favicon.svg` (same artwork blob as Glint `icons/source/glint.svg`, under a different path) | Remove; independently replace |
| 3 | Independently authored Lythora material | **2** | `NOTICE`, `PROVENANCE.md` | Retain; rewrite for post-clean-room state |
| 4 | Standard licence text (not authored expression) | **2** | `LICENSE` (MIT text, Adham copyright line), `LICENSES/MIT-Upstream.txt` (same MIT text) | Retain as texts. `LICENSE` copyright line → Lythora attribution at clean-room completion (owner direction already given; execution deferred) |
| 5 | Third-party program marks | **1** | `docs/ms-store-badge-dark.svg` | Remove; re-obtain per Microsoft badge guidelines only if Store distribution is revived |
| 6 | Lythora-rewritten documents | **2** | `README.md` (substantially rewritten), `THIRD_PARTY_NOTICES.md` (rewritten; Glint's notices used as research reference only) | Retain; refresh after dependency re-resolution |

**Check: 224 + 30 + 2 + 2 + 1 + 2 = 261.** Every tracked file appears exactly once.

Remove-or-replace scope: **255** (classes 1 + 2 + 5). Retain set: **6** (`NOTICE`, `PROVENANCE.md`, `README.md`, `THIRD_PARTY_NOTICES.md`, `LICENSE`, `LICENSES/MIT-Upstream.txt`) — of which 4 are refreshed at completion.

## 5. Where the M0.3 numbers went wrong (documented, not guessed)

- M0.3 §1's "A=253/B=3/C=5" mixed derivation categories with the §7 split and never reconciled with it. The corrected split above is authoritative.
- `LICENSE` was called Lythora-authored in M0.3 §3; it is byte-identical to Glint's and upstream's MIT text (verified this turn).
- `alternativeto-badge.svg` and `glint-promo.gif` were listed as "Category B uncertain" in M0.3 §5; they are in fact byte-identical inherited material (class 1). Uncertainty was overstated.
- The "5 Lythora-authored" figure should have been **2** (plus 2 licence texts and 2 rewritten documents, which are different things).

## 6. Unresolved items (explicit, not guessed)

1. Pre-baseline authorship of the 73 baseline files: **Unknown** — origin unrecoverable (M0.2). Does not affect disposition: all are removed under the clean-room decision regardless.
2. Reproducibility of the 28 regenerated store PNGs from committed sources: **untested** (no build environment in audit scope).
3. `tests/fixtures/*.init.mp4` generation provenance: **Unknown**; disposition unaffected (regenerate independently in Lythora).

No other M0.3 conclusion required correction. The clean-room scope (~255 files), subsystem complexity ratings, dependency inputs, and identity inventory stand as published.