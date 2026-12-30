# Lythora — Authorization Boundary Addendum

**Status: APPROVED — EFFECTIVE. Owner approval granted 2026-12-30 (Decision B, Option B: all four flagged matters confirmed; no textual amendments directed).**
**Date:** 2026-12-25 (original draft); **corrected 2026-12-27** under the M0.5.9.1 source-completeness correction — AIE-GOV-008 V03.4 traceability only; no other provision changed. **Approved 2026-12-30** unchanged, under the M0.6 Owner Decision Record (`report/M0.6/Lythora_M0.6_Owner_Decision_Record.md`).
**Prepared by:** Saffron (Perch operator), under the M0.5.9 draft assignment, as corrected by M0.5.9.1. **Approved by:** the Project Owner, 2026-12-30 (Decision B, Option B).
**Milestone:** M0.5.9 (draft); approved under M0.6 (2026-12-30).
**Publication status:** This approved version is published to `review` under the M0.6 assignment. The historical draft `Lythora_M0.5.9_Authorization_Boundary_Addendum_DRAFT.md` is preserved unchanged. **Approval:** granted by the owner on 2026-12-30 (Decision B, Option B; see the M0.6 Owner Decision Record). **Effect:** effective from 2026-12-30. **This approval authorizes no implementation or other activity by itself** (see §I); each activity requires its own explicit, task-specific authorization.
**This document is an approved governance policy, effective 2026-12-30. Approval of this policy does not authorize implementation, repository mutation, publication, or any other activity: every activity still requires its own explicit, task-specific owner authorization (§C, §D, §I).**

---

## A. Purpose and relationship to existing governance

**This addendum supplements, and does not replace, amend, or supersede, the existing Lythora authorization boundary.** The owner confirmed this supplementary precedence interpretation on 2026-12-30 (Decision B, §A). Its purpose is to collect into one enforceable document the boundaries that currently live across several accepted milestone records, so that future assignments and agents can apply them without reconstructing them from history.

**Governing documents this addendum draws on** (full mapping in `Lythora_M0.5.9_Governance_Source_and_Traceability.md`):

1. The M0.5.9 assignment itself (owner instruction; the only source for the authorization model in this draft).
1b. **AIE-GOV-008 — Agent Development and Delegation Policy, version 0.3.4, release designation V03.4** (filename: `AIE-GOV-008_Agent_Development_and_Delegation_Policy_V03.4_REPLACEMENT.md`). **Status: approved cross-project governance reference for the Autonomous AI Entity project (effective 2026-11-05; document owner and approval authority: Emne, Project Owner; governing authority: AIE-GOV-001; supersedes V03.3).** The document was **not located in the Lythora project workspace or repository** during the original search; it exists in the owner's ChatGPT Library. The owner subsequently supplied source extracts from that document for the M0.5.9.1 correction. **Formal applicability/adoption as a Lythora policy has not been established by the inspected Lythora records** (see the precedence note below and the traceability document). This addendum does not adopt, import, or amend AIE-GOV-008.
2. `report/M0.4/Lythora_M0.4_Clean_Room_Implementation_Governance.md` (accepted technical record: clean-room material classes, inspection boundary, roles).
3. `report/M0.4/Lythora_M0.4_Git_and_Repository_Strategy.md` (accepted technical record with an owner-approved element: the orphan `app` branch strategy; §4 guardrails).
4. `report/M0.5.5/Lythora_M0.5.5_Directed_Broadcast_Risk_Pending_Owner_Decision.md` and `report/M0.5.5/Lythora_M0.5.5_Decision_Traceability_Open_Gates_and_Acceptance_Report.md` (accepted records establishing the pending owner-decision status).
5. The M0.5.x decision records and acceptance reports through M0.5.8 (accepted technical records; each states that no owner decision was created or inferred by that milestone).
6. The owner's assignment instructions recorded across milestone assignments M0.2–M0.5.8 (owner decisions and authorization statements, as quoted in the accepted records).

**Precedence — three distinct tiers, in order:**

1. **Existing owner-approved Lythora decisions and governance records** (items 2–6 above) govern Lythora. This addendum claims no authority to amend any of them, any shared or external governance policy, or any owner decision. Where this draft and an existing record differ, the existing record governs pending owner resolution.
2. **This addendum was approved by the owner on 2026-12-30 (Decision B, Option B) and is effective from that date.** The four flagged matters (§H, §D, §F, §A) were confirmed without textual amendment; the addendum is effective exactly as drafted. The historical draft remains preserved for provenance.
3. **AIE-GOV-008 V03.4 (item 1b) is an approved cross-project governance reference for the Autonomous AI Entity project.** The owner decided its applicability on 2026-12-30: **Decision A, Option A  retained as a non-binding cross-project reference only** (see the M0.6 Owner Decision Record). It is therefore neither a Lythora parent document nor a Lythora governing authority, and no provision of this addendum relies on it as binding Lythora authority. Where any provision appears consistent with AIE-GOV-008's supplied extracts, the traceability document says so explicitly; that consistency does not make AIE-GOV-008 a binding Lythora authority. Any future selective adoption requires a separate explicit Lythora owner decision.

**Provenance correction (M0.5.9.1):** the original M0.5.9 draft recorded AIE-GOV-008 as "not located" in the Lythora project materials, the repository, or the searched workspace directories. That finding was accurate as a statement about those locations, but incomplete as a statement about existence: the owner subsequently confirmed that AIE-GOV-008 V03.4 exists in the owner's ChatGPT Library (approved governance document; effective 2026-11-05; supersedes V03.3), and supplied source extracts for this correction. The original draft made no claim that the document did not exist; it made no claim about its contents. This corrected version now cites only the supplied extracts (see the traceability document, source S11 and §2 mapping) and draws no content from any other part of the source.

## B. Authority model

1. **The owner holds final authority** over project direction, scope, technical decisions, policy adoption, risk acceptance, and approval of any work.
2. **Agents act only within their assigned scope.** An agent may inspect, analyze, recommend, and draft solely what its current assignment identifies.
3. **An agent-generated report, recommendation, acceptance report, or completion handoff does not constitute owner approval.** Approval requires an explicit owner statement about the specific decision or activity.
4. Agents must not treat their own prior work, a roadmap, or technical necessity as authorization for anything beyond the assigned task.

## C. Assignment authorization requirements

Before any work begins, a new assignment must state, at minimum:

1. **Permitted scope** — the specific work authorized, including deliverables and their exact destinations.
2. **Source materials** — which documents and sources may be read or used.
3. **Allowed side effects**, each stated separately where relevant:
   - source or configuration changes;
   - dependency changes;
   - tests, builds, and runtime execution;
   - installation or environment modification;
   - branch creation or switching;
   - commits;
   - pushes;
   - pull requests;
   - publication of reports;
   - releases or deployment;
   - external communication or services.
4. **Prohibitions or stop conditions**, where any exist.

**Silence is not permission.** Any side effect not expressly listed in the assignment is not authorized, regardless of how necessary the agent may believe it to be.

## D. Permitted work versus prohibited side effects

Permission to **inspect or draft** does not imply permission to **modify, install, execute, commit, push, publish, release, or communicate externally**. Each activity class requires its own express authorization. Specifically:

- Drafting a document locally authorizes neither committing it nor publishing it.
- Reading a repository authorizes neither branching nor pushing to it.
- Producing an acceptance report authorizes neither implementing its recommendations nor closing its open gates.
- Preparing a publication procedure (as several milestones did) is itself the authorized work; it does not carry forward into the next milestone's publication.

## E. Authorization scope and expiration

1. Milestone-specific authorization is **bounded by the assigned task**.
2. It **terminates** when the assigned work is completed or stopped.
3. It **does not automatically carry over** to another milestone, however similar the next task appears.
4. **Owner acceptance of resulting deliverables does not authorize additional work or side effects.** Acceptance is a status on the deliverable (§F), not a delegation.

## F. Document and decision status

The following five statuses are distinct and must not be conflated:

| Status | Meaning |
|---|---|
| **Drafted** | An agent prepared the material. No owner involvement implied. |
| **Submitted** | The material was presented for review. Still no decision. |
| **Accepted** | The owner accepted the deliverable as work product. |
| **Approved** | The owner explicitly approved a stated decision or policy. |
| **Authorized** | The owner explicitly permitted a stated activity or side effect. |

**Acceptance of a report must not be represented as blanket approval** of every recommendation, technical assumption, unresolved risk, or open gate inside it. Each of those retains its own status until the owner acts on it individually. This addendum has been **drafted, submitted, and accepted as a documentation work product** by the owner (M0.5.9 acceptance; published to `review` under M0.5.9.1, as amended by M0.5.9.2); and was **Approved by the owner on 2026-12-30 (Decision B, Option B)** as effective Lythora governance policy. It is **not Authorized** to permit implementation or any other activity: approval of this policy is not activity authorization.

## G. Clean-room and provenance boundary

Preserved from the accepted records (M0.4 Clean-Room Implementation Governance §§1–2; M0.5.6/M0.5.8 supersession records):

1. **Lythora is being independently implemented.** The project is an "independently implemented replacement with documented provenance controls". This wording is the standard; no document claims absolute legal clean-room status.
2. **Glint may be used as a high-level product reference** for observed behaviour, features, user experience, and general product requirements.
3. **Prospective implementation work must not inspect, copy, translate, mechanically transform, or cosmetically modify** inherited Glint source code, or materials whose provenance or licensing remains uncertain. The excluded material classes are those listed in the M0.4 governance report (Glint source, tests, fixtures, internal algorithms, implementation-specific documentation, assets, and cosmetic transforms of any of these).
4. **The historical record is not misrepresented:** the M0.2/M0.3 audits did inspect inherited Glint source for provenance and replacement planning. That inspection happened, is documented, and is not undone by this boundary. The boundary governs *prospective* implementation work only.
5. **Documenting this boundary does not complete or legally establish clean-room implementation.** Completion requires the replacement work itself plus the provenance verification gates (blob-disjointness, similarity review, identity sweep, dependency check) defined in the M0.4 governance report.
6. The M0.3 file inventory (255 remove-or-replace files) remains the authoritative classification of inherited implementation material.

## H. Escalation and stop conditions

An agent must **stop and report** — not proceed, improvise, or "continue as appropriate" — when any of the following occurs:

1. The assignment's scope is ambiguous about what is or is not authorized.
2. A new side effect becomes necessary that the assignment does not list.
3. A task conflicts with an owner decision or an accepted record.
4. A governing source is missing, contradictory, or cannot be located (as with AIE-GOV-008 in this draft).
5. A licensing or provenance concern appears.
6. Work would cross a protected repository or authorization boundary (for example: writing to `main` or the application branch, publishing without express permission, force-pushing, rewriting history, or touching files outside the assigned deliverable paths).

Reporting means stating the exact condition and evidence, and awaiting owner direction. It does not mean choosing the more permissive reading.

## I. Explicit non-authorization statement

**This addendum, although approved and effective, authorizes no implementation, no milestone continuation, no repository mutation, and no external action.** It grants no publication authority of its own: the addendum does not authorize its own publication; any publication must be separately authorized by the owner. The draft publication performed under the M0.5.9.1 assignment (commit ${q}e10346da46051c5d89c84fe3f7d236dd2c0c6b1c`) and this approved publication under the M0.6 assignment were separately authorized. Its effect is to consolidate and clarify boundaries that already exist; existing owner-approved records retain precedence (Decision B, §A). It changes no status of any unresolved owner decision or open gate.

In particular, and without limitation:

- The **directed-broadcast residual risk remains UNACCEPTED — PENDING EXPLICIT OWNER APPROVAL** (status preserved verbatim from the M0.5.5 record; this draft neither accepts, rejects, nor reopens it).
- All deferred owner decisions remain deferred: code-signing certificate budget, Apple developer account, store packaging, `LICENSE` copyright-holder string, and the conditional encoder-licensing decision.
- All runtime, implementation, generator, and CI gates recorded through M0.5.8 remain open.
- No branch, commit, push, pull request, tag, release, deployment, installation, or external communication is authorized by this document.

---

*End of approved document. Prepared under the M0.5.9 assignment, as corrected under M0.5.9.1 and M0.5.9.2, and approved unchanged by the owner on 2026-12-30 (Decision B, Option B; M0.6 Owner Decision Record). Published on the Lythora ${q}review` branch under the M0.6 assignment. Effective from 2026-12-30; authorizes no activity by itself.*