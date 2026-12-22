# Lythora M0.2 — Q1 Clearance Decision

**Date:** 2026-12-22 · **Investigator:** Saffron (Perch operator) · **Status:** Recommendation for owner review. Nothing has been sent to anyone; no repository changes.

---

## 1. Recommendation: **Outcome 2 — Written permission required** (with a fast path to Outcome 1)

The evidence does **not** support Outcome 1 (chain established), and does not yet justify Outcome 3 (replacement), because there is a single, cheap, high-probability resolution path that has not been exhausted: **asking Adham Yasser directly.**

### Why not Outcome 1

The chain of title for the 73 baseline-origin files is missing and was not recoverable in M0.2:

- `dim0/glint` and commit `ab23573` are unreachable through every channel tested (GitHub API, both forks, archive.org, Software Heritage, web search — all documented in the recovery report).
- The baseline entered Glint with **no license**: the imported README itself said "No license is set yet," and MIT appeared only later (`0ae659e`, ~17 hours after import).
- The claimed identity of `e106802` with `ab23573` rests solely on Adham's commit message.
- A maintainer's later MIT declaration does not convey rights to third-party material he incorporated. Per the assignment's own constraint: no ownership may be inferred from commit counts, admin rights, or the act of adding a license.

### Why not Outcome 3

Replacement is disproportionate today: the uncertain material is a coherent, actively maintained codebase that its current owner has publicly released under MIT for over two months, with a documented contribution policy. Nothing suggests adversarial rights. Replacement should remain the fallback **only if** the permission path fails.

### The decisive open question

Everything hinges on one fact only Adham knows with certainty: **what was `dim0/glint@ab23573`, and did he have the right to import and MIT-license it?** Three scenarios, all resolved by one honest answer from him:

- **(a) It was his own earlier work** (e.g. under another account, or the "Lumen" predecessor — the baseline code's `lumen.player.v1` migration key hints at exactly this). Then his MIT grant covers everything and Q1 closes as **Outcome 1**, with his written statement as the chain-of-title document.
- **(b) It was a collaborator's or third party's work, licensed or transferable to him.** Then we need that party's confirmation (or his evidence of the transfer), and Q1 closes.
- **(c) It was third-party code incorporated without any license.** Then Q1 becomes **Outcome 3** for the affected material: exclude, replace, or obtain the original author's permission.

## 2. Evidence supporting the recommendation

(All labels per the M0.2 evidence standard; full citations in the companion reports.)

- **Verified:** baseline tree contains no license of any kind; its own README states none is set.
- **Verified:** `dim0/glint` 404s; no archive (archive.org, SWH) holds it; commit `ab23573` unreachable in every fork.
- **Verified:** MIT added post-import at `0ae659e` by the repository owner; `LICENSE` names only Adham Yasser.
- **Verified:** Agil's PR #25 was submitted under an explicit in-force MIT contribution policy (CONTRIBUTING.md); residual risk low, optional confirmation available.
- **Corroborated:** baseline code is a rename-import of an earlier "Lumen"-era project, not Adham's original composition — meaning the missing chain is real, not a documentation artifact.
- **Unknown:** the identity and licensing position of the original author(s). This is the one gap; it is a *person* gap, not a technical one, which is why Outcome 2 is the right frame.

## 3. Outstanding questions (for the permission request)

1. What repository was `Origin` for the baseline import, and who authored `dim0/glint@ab23573`? Is "dim0" a separate person, or your own earlier account/project (including any "Lumen" predecessor)?
2. Under what license did that original code exist at import time, and were you authorized to re-release it under MIT?
3. If any part was third-party: who holds the rights, and can you provide their permission or evidence of assignment?
4. Do you confirm, as copyright holder, that all post-baseline Glint contributions (your 69 commits, and the merged PR #25 content you co-edited) are validly MIT-licensed?
5. (Optional, to Agil / GitHub `Phanisment0`) Do you confirm your PR #25 contribution was made under the repository's MIT contribution terms?

## 4. Proposed permission-request draft — FOR OWNER REVIEW ONLY, NOT SENT

> **Subject: Quick licensing confirmation for the Glint codebase (Lythora)**
>
> Hi Adham,
>
> I'm preparing a derived project (Lythora) based on Glint 0.2.6 (commit 7f20840) and want to make sure the licensing chain is airtight before anything goes public. Glint's repo carries MIT with you as copyright holder, which covers everything clearly, but the history starts with a reconstructed baseline commit referencing `dim0/glint@ab23573`, and that original repository is no longer available online.
>
> Could you confirm:
> 1. Whether `dim0/glint` was your own earlier work/project (including any predecessor name, e.g. a "Lumen" project), or someone else's code;
> 2. If it was someone else's: that you had the right to incorporate and re-license it under MIT (or a pointer to the original author, whom I can ask);
> 3. Your confirmation that, as copyright holder, the Glint codebase as of 7f20840 is validly released under MIT for derivative works.
>
> A short written reply (even a yes/no with one line of context) is all I need; I'd preserve it as the provenance record. Happy to credit you exactly as the repo does (Copyright (c) 2026 Adham Yasser, MIT), and I will not publish anything until this is settled.
>
> Thanks!

Notes on the draft: it asks for a chain-of-title statement, not a legal opinion; it does not presume he lacks rights; and its worst case (he says "third party's code") still moves us forward. Nothing has been sent. **Owner must review and authorize before any contact.**

## 5. Exact next actions required from the owner

1. **Review this decision and the draft.** Approve, edit, or reject the permission request. (Decision genuinely the owner's — it involves contacting a real person.)
2. If approved: send the request to Adham Yasser (GitHub `Adham-ELtawil`; he is reachable via the Glint repository issues/PR thread if no other channel is preferred — your choice of channel).
3. Optionally, in parallel: a one-line MIT-terms confirmation request to Agil (`Phanisment0`). Low priority.
4. **If Adham confirms scenario (a) or (b):** save his written reply into the provenance record (e.g. `report/M0.2/`), update `PROVENANCE.md` §4 to record Q1 as resolved-with-evidence, and lift the distribution gate. Remaining obligations: keep the MIT notice + "Copyright (c) 2026 Adham Yasser" in all distributions (already satisfied by `NOTICE` + `LICENSES/MIT-Upstream.txt`), and document Agil's contribution (already in `NOTICE`).
5. **If scenario (c) or no response:** trigger Outcome 3 planning for the affected material — options in order of cost: (i) exclude the affected files (large blast radius for core player code — probably impractical); (ii) clean-room re-implementation of the baseline-origin core (significant work; the file-level report scopes what would need replacing); (iii) locate and ask the original author if identifiable. Do not begin any of these without a new owner decision.
6. Keep `public/sample/*` excluded regardless — that decision does not depend on Q1's outcome.

## 6. Public distribution status

**BLOCKED.** No public push to `Emne-Eiji/Lythora` and no public release containing inherited code until Q1 is resolved as above. The local repository (single commit `32a86f1`, no remote) remains private preparation, which is not gated. This reaffirms gate G1 from M0.1; M0.2 found no new evidence that would lift it, and no evidence that would make distribution unlawful-per-se either — the state is precisely "insufficient evidence, resolvable by one written statement."

## 7. Caveats

This is an engineering and documentation assessment, not legal advice. If Adham's answer is ambiguous, or if scenario (c) emerges with an uncooperative original rights holder, qualified legal advice is the appropriate next step before any distribution decision.