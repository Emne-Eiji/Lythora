# Lythora M0.4 — Git and Repository Strategy

**Date:** 2026-12-22 · **Operator:** Saffron (Perch) · Recommendation only; no branch, commit, push, or remote change performed.

## 1. Current state (Verified)

- Local `main`: single parentless commit `32a86f1`, 261 tracked files — all of which M0.3/M0.4 established as inherited Glint material (255 remove-or-replace) plus 6 retained documents.
- Remote `review`: orphan branch, two commits (`ef98c81` M0.2 reports, `54acd3d` M0.3 reports), documentation only. **Stays a documentation branch; no application source is ever added to it.**
- Remote has no `main` branch yet. GitHub HEAD/default currently points at `review`.

## 2. Recommendation

**Establish a fresh application history on a new orphan branch `app`, and keep `main` local-only until the application is ready to publish.** Rationale:

- The existing `main` commit's tree is 97% inherited material. Carrying it forward means the public history's first commit is the inherited codebase — exactly what the clean-room decision exists to avoid, and it would force an awkward "remove everything" commit later.
- A fresh orphan `app` branch starts the application history at the first independently implemented commit. Provenance story is clean: history begins with Lythora work, period.
- The `review` branch keeps the audit trail (M0.2/M0.3 reports) untouched and separate.
- Nothing is deleted or rewritten: `main` stays local as the frozen reference tree (useful for behavioural comparison and as the M0.3 evidence baseline) until the owner decides its fate after the application lands.

## 3. Exact steps for later owner approval (not executed now)

1. `git switch --orphan app` (creates unborn branch; working tree untouched at this point).
2. `git rm -r --cached .` is **not** needed on an unborn branch; instead build the tree deliberately: start from an empty index and add only the files the new application brings (scaffold + retained docs rewritten for Lythora). The retained documents (`README.md`, `NOTICE`, `PROVENANCE.md`, licence texts, `THIRD_PARTY_NOTICES.md`) are re-added in their refreshed form.
3. First commit: `chore: scaffold Lythora application skeleton` — toolchain configs, project identity (`lythora` names), CI skeleton, provenance ledger seed.
4. Subsequent milestones commit per the roadmap; each commit's message references its milestone and spec.
5. When the Windows gate passes and the owner approves publication: push `app` and set it as the default branch (replacing `review` as HEAD), or push it as `main` — owner choice at that time. `review` remains for audit documents.
6. Only after the application history is published and stable does the owner decide whether local `main` (inherited tree) is archived, kept private, or discarded. **Not recommended: pushing the inherited `main` to GitHub at any point** — it would publish the unresolved-provenance codebase.

## 4. Guardrails

- `review` never receives source code (existing rule; keep it).
- No force-push, no history rewrite of any published branch, ever, without a separate explicit owner authorization.
- The inherited local `main` is never merged into `app`; the branches share no history by design (orphan).
- Commit attribution: Perch co-author trailers per existing practice; no Glint authorship is ever claimed in Lythora commits.

## 5. Open owner decisions (this report)

1. Approve the orphan-`app` strategy (or choose an alternative).
2. At publication time: default branch = `app` pushed as-is vs renamed `main`.
3. Eventually: fate of the local inherited `main` (archive vs delete) — deferrable well past first release.