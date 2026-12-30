# Lythora M0.5.10 — Governance Disposition: Owner Decision Brief

**Date:** 2026-12-27 · **Operator:** Saffron (Perch) · **Status: ADVISORY — NOT AN OWNER DECISION. NOT A GOVERNANCE POLICY. NOT AN IMPLEMENTATION AUTHORIZATION.**

**Purpose:** prepare the decision record for the Lythora Project Owner covering two outstanding governance decisions:

- **Decision A — AIE-GOV-008 V03.4 applicability to Lythora.**
- **Decision B — Disposition of the M0.5.9 Authorization Boundary Addendum.**

**Acceptance context (confirmed):** the owner has accepted the M0.5.9 documentation deliverable, including the M0.5.9.1 source-completeness correction and M0.5.9.2 publication-state correction. **That acceptance is acceptance of the completed documentation work product. It is not approval of the proposed addendum as an effective Lythora policy, and it does not adopt AIE-GOV-008 for Lythora.** This brief organizes the outstanding decisions, explains their implications, identifies dependencies and conflicts, and provides reasoned recommendations. **It decides nothing. It does not select either option.**

---

## 1. Source inventory

All sources below were inspected directly from the `review` branch at commit `fd855b2281371aa4978bbbc81253d6f01374269b` (M0.5.9.2, the latest accepted documentation milestone; parent `e10346da46051c5d89c84fe3f7d236dd2c0c6b1c`; local `main` baseline `32a86f18d23444342f88f1e9207dfe02397309d6`, all verified resolvable). No source was reconstructed from summaries.

| # | Source | Location | Type |
|---|---|---|---|
| S1 | M0.5.9 Authorization Boundary Addendum (DRAFT) | `report/M0.5.9/Lythora_M0.5.9_Authorization_Boundary_Addendum_DRAFT.md` | Draft — NOT OWNER-APPROVED |
| S2 | M0.5.9 Governance Source and Traceability | `report/M0.5.9/Lythora_M0.5.9_Governance_Source_and_Traceability.md` | Accepted technical record (draft support) |
| S3 | M0.5.9 Acceptance and Open Items | `report/M0.5.9/Lythora_M0.5.9_Acceptance_and_Open_Items.md` | Accepted technical record |
| S4 | M0.5.8 Decision and Traceability Record | `report/M0.5.8/Lythora_M0.5.8_Decision_and_Traceability_Record.md` | Accepted technical record |
| S5 | M0.5.8 Acceptance Report | `report/M0.5.8/Lythora_M0.5.8_Acceptance_Report.md` | Accepted technical record |
| S6 | M0.5.8 Cross-Document Supersession Map | `report/M0.5.8/Lythora_M0.5.8_Cross_Document_Supersession_Map.md` | Accepted technical record |
| S7 | M0.5.5 Directed-Broadcast Risk record | `report/M0.5.5/Lythora_M0.5.5_Directed_Broadcast_Risk_Pending_Owner_Decision.md` | Accepted technical record preserving a pending owner decision |
| S8 | M0.5.5 Decision Traceability / Open Gates / Acceptance Report | `report/M0.5.5/Lythora_M0.5.5_Decision_Traceability_Open_Gates_and_Acceptance_Report.md` | Accepted technical record |
| S9 | M0.5.3 Decision and Traceability Record | `report/M0.5.3/Lythora_M0.5.3_Decision_and_Traceability_Record.md` | Accepted technical record |
| S10 | M0.4 Clean-Room Implementation Governance | `report/M0.4/Lythora_M0.4_Clean_Room_Implementation_Governance.md` | Accepted technical record |
| S11 | M0.4 Git and Repository Strategy | `report/M0.4/Lythora_M0.4_Git_and_Repository_Strategy.md` | Accepted technical record (recommendation only) |
| S12 | M0.5.9 assignment text (owner instruction) | Assignment §§1, 4, 5, 7, 8 | Owner instruction (draft-assignment scope) |
| S13 | M0.5.9.1 assignment text (owner instruction; §4 supplied extracts) | Assignment §4 | Owner instruction; permitted source text for AIE-GOV-008 content |
| S14 | M0.5.10 assignment text (owner instruction) | Assignment §§1–14 | Owner instruction (advisory-brief scope) |
| S15 | AIE-GOV-008 — Agent Development and Delegation Policy, version 0.3.4, release designation V03.4 (`AIE-GOV-008_Agent_Development_and_Delegation_Policy_V03.4_REPLACEMENT.md`) | Owner's ChatGPT Library; **not in the Lythora repository** | Approved cross-project governance reference (Autonomous AI Entity project); formal Lythora applicability NOT established |

**Evidence limits (recorded, not papered over):**

- **AIE-GOV-008 content beyond the supplied extracts is not available to this brief.** No independent file hash, complete filesystem inspection, or reading of any section outside S13's extract list was claimed or performed. All statements about AIE-GOV-008 content in this brief are drawn solely from S13 (the M0.5.9.1 assignment's supplied extracts) and the owner-confirmed document facts in §2 below.
- **The orphan-`app` branch approval's evidence trail has a documentation gap.** S2 (M0.5.9 traceability) cites "report/M0.5.3/Lythora_M0.5.3_Decision_and_Traceability_Record.md §2 ([OWNER] The fresh orphan app branch strategy … is approved)". Inspection of S9 shows the decision record itself contains **no** such approval line: its §5 records the deferred set and states "No M0.5.3 correction required a new owner decision". The approval is evidenced instead by the **M0.5.3 assignment's §1 binding-decisions list** ("The owner approves the fresh orphan app branch strategy"), which the M0.5.3 assignment expressly made authoritative. This brief treats the orphan-`app` strategy as owner-approved on the strength of that assignment instruction, **not** on the S2 citation. No conclusion in this brief depends on the mis-citation. The S2 citation was corrected by the M0.5.10.1 correction (published at 6544d977): the traceability document now evidences the approval from the M0.5.3 assignment §1 binding-decisions list and states plainly that the earlier citation was incorrect. The historical fact of the mis-citation is preserved here, not rewritten.
- The M0.5.9 acceptance record's §2 source table (S3) retains one stale citation: its M0.3 row notes the set contains `Lythora_M0.3_File_Level_Provenance.md` — that file does not exist in the M0.3 set; the provenance content is in M0.2's `Lythora_M0.2_File_Level_Provenance.md`. The note is accurate as written and is not relied on for any decision in this brief.

## 2. M0.5.9 acceptance context

**Facts (confirmed):** The owner accepted the M0.5.9 documentation deliverable: the three reports (addendum draft, governance source and traceability mapping, acceptance and open-items record), including the M0.5.9.1 source-completeness correction (AIE-GOV-008 traceability) and the M0.5.9.2 publication-state correction (publication-status wording only). The acceptance record (S3) confirms no owner decision or open gate changed status as a result.

**What that acceptance is not (confirmed by the records themselves):**

- **Not approval of the addendum as an effective Lythora policy.** The addendum is marked **DRAFT — NOT OWNER-APPROVED** in every version; §F of the addendum itself distinguishes Accepted from Approved; S3 confirms "No policy has been adopted by this assignment."
- **Not adoption of AIE-GOV-008 for Lythora.** S3 §3.1 and S2 §2.1 classify AIE-GOV-008 as an approved cross-project governance reference whose formal applicability/adoption as Lythora policy **has not been established**; the owner decision (a)/(b)/(c) remains unresolved.
- **Not authorization for implementation, publication beyond the review branch, or any side effect.** The M0.5.9.2 publication itself was separately authorized by M0.5.9.1 §9 and changed neither draft status nor any authorization.
- **Not closure of any gate or risk.** The directed-broadcast residual risk remains **UNACCEPTED — PENDING EXPLICIT OWNER APPROVAL** (S7, status line 5, preserved verbatim through M0.5.9.1, M0.5.9.2, and M0.5.8). The deferred set (code-signing certificate budget, Apple developer account, store packaging, `LICENSE` copyright-holder string, conditional encoder-licensing decision) is unchanged.

**Interpretation (this brief's assessment, not a fact):** M0.5.9 acceptance is best understood as the owner accepting that the boundary documentation is now *findable, consistent, and ready for disposition*. The two decisions in §§3–4 below are the only things still standing between the accepted documentation and an effective governance position.
## 3. Decision A — AIE-GOV-008 V03.4 applicability to Lythora

### 3.1 Source facts (owner-supplied, confirmed by the owner)

AIE-GOV-008, "Agent Development and Delegation Policy", version 0.3.4 (release designation V03.4), is an **approved** governance document for the **Autonomous AI Entity** project. Effective **2026-11-05**. Document owner and approval authority: **Emne (Project Owner)**. Governing authority: **AIE-GOV-001**. Supersedes V03.3. The document lives in the owner's ChatGPT Library, not in the Lythora repository.

**Available content:** only the extracts supplied in the M0.5.9.1 assignment (§4): §1 (authority/accountability model), §2.1–2.4 (roles), §3.1 (written assignments), §3.3 (permission matrix defaults), §4 (authority boundaries), §5 (default file/environment procedure), §12.2/OI-008-5 (governance record integrity), and Annex A (assignment template, expiry/approval-record fields). **All analysis below is confined to those extracts.** Anything else in the document is unexamined, and no provision of this brief asserts anything about it.

**What the extracts show (quoted in the M0.5.9.1 assignment; traced in S2's §2 mapping):**

- §1: authority is "exclusive and unambiguous": Emne is the sole Project Owner, sole accountable human, sole decision-maker; agents have "no independent authority or responsibility"; agent output "is never itself a decision, authorization, approval, acceptance, or effective governance document".
- §2.1: the Project Owner alone defines objectives/priorities, confirms/rejects decisions, authorizes work, approves/accepts deliverables, grants/revokes agent permissions, approves material architecture decisions, and controls governance-document effectiveness/amendment.
- §2.2: a task agent performs only work specified in an owner-authorized assignment; carrying out an assignment confers no independent authority, and the agent cannot enlarge its scope, authorize further work, or accept the result.
- §2.3: an independent reviewer provides findings and evidence only; cannot approve, accept, authorize, merge, release, or make a governance document effective.
- §2.4: an integrator may combine approved work within an owner-authorized assignment and resolve only implementation details already determined by approved requirements; ambiguity, conflicts affecting requirements, or proposed direction changes must be referred to the owner.
- §3.1: every assignment must specify at minimum twelve items (identifier/version, objective/context, authoritative documents, inputs/prerequisites, scope/exclusions, repository/environment permissions, allowed/prohibited operations, deliverables, tests/evidence, acceptance criteria, handoff format, escalation conditions, named accountable human owner). "A vague instruction to finish a project is not sufficient delegation for work that changes code, data, permissions, or infrastructure."
- §3.3 (defaults): reading assigned scope only; file changes only within assignment scope; network access no unless approved; commits per assignment; production/customer data no unless explicitly authorized; governance/permission drafts only when specifically assigned, in a separate non-authoritative staging area; **no direct write or publication access to authoritative governance or permission records**; external publication/messaging/deployment no unless specifically authorized; self-approval/self-acceptance prohibited.
- §4: agents may provide opinions, analysis, recommendations, reviews, and evidence; may draft/transcribe only decisions already made by Emne; must never convert a recommendation, draft, inference, silence, or their own assessment into a decision or authorization; "Only Emne may confirm or reject a decision; authorize work or actions; approve or accept a deliverable; or make a governance document effective, amend it, supersede it, withdraw it, or make it obsolete."
- §5: default workflow is "inspect first; request approval before creating or modifying files", with inspection of repository root, relevant files/current status, existing affected work, and proposed changes/commands where material.
- §12.2/OI-008-5: owner is sole decision-maker; drafts remain non-authoritative until owner confirms and authorizes; agents must not publish/modify authoritative governance or permission records; owner controls authoritative publication; drafts in a separate non-authoritative staging area; technical separation, access restrictions, owner-controlled publication, audit logging, and verification remain required. **OI-008-5 remains OPEN until those technical controls are implemented and verified.**
- Annex A: the assignment template requires explicit expiry and approval-record fields, including the owner's approval decision and corresponding decision-log/document-control entry.

### 3.2 The three options, analysed

#### Option A — Retain as a non-binding cross-project reference

- **What it means:** AIE-GOV-008 remains an approved policy of the Autonomous AI Entity project. Lythora may refer to it as an example/consistency reference, but it does not govern Lythora.
- **Governance clarity: high.** No ambiguity: every Lythora rule remains traceable to a Lythora record or an owner instruction. The status of every provision is knowable from Lythora documents alone.
- **Consistency with existing Lythora records: high.** The supplied extracts overlap heavily with what Lythora's records already say (owner-only decision authority; assignment-scoped side effects; review findings advisory; drafts non-authoritative until owner confirmation). Retention as reference costs nothing in consistency.
- **Duplication/maintenance burden: lowest.** One explicit owner decision record only; no new policy documents and no parallel hierarchy to keep in sync.
- **Version/amendment implications: none.** Lythora does not inherit AIE-GOV-008's amendment cycle; AIE-GOV-001's authority over the source is irrelevant to Lythora.
- **Risk of unintended cross-project policy inheritance: lowest.** No provision is imported by default; agents cannot accidentally treat AIE-GOV-008 text as Lythora authority because the classification is explicit in S2 §2.1.
- **Conflict resolution: not needed** — there is no imported rule to conflict with Lythora records. If a Lythora record and an AIE-GOV-008 extract disagree, Lythora's record governs by construction.
- **Consequences for future assignments:** assignments continue to be written from Lythora records alone; AIE-GOV-008 extracts may be cited as illustrative consistency evidence, clearly labelled non-binding. No change to assignment format or volume.
- **Additional decisions/documentation needed:** one explicit owner decision record selecting Option A (see §3.3). The current classification (S2 §2.1) already states the interim treatment, but silence does not formally select Option A.
- **Disadvantages/risks:** (i) Lythora forgoes any cross-project consistency benefit from formal adoption; (ii) future agents might still find AIE-GOV-008 extracts in the Library and assume applicability — mitigated by keeping the explicit classification in the traceability record (already present).

#### Option B — Selective adoption

- **What it means:** The owner explicitly identifies particular principles or provisions to adopt for Lythora. Each adopted provision must be recorded as a Lythora owner decision, with its scope, wording, applicability, and any necessary adaptation.
- **Governance clarity: high if disciplined, medium if not.** Each adopted provision is a Lythora decision with its own record; unadopted provisions remain non-binding by default.
- **Consistency: high** — adoption is chosen provision-by-provision against the existing records.
- **Duplication/maintenance burden: moderate.** Each adopted provision needs a Lythora decision record and wording; the set is bounded by what is adopted (likely few, since the extracts largely restate what Lythora already has).
- **Version/amendment implications: manageable.** Adopted provisions are frozen as Lythora decisions at adoption time; later AIE-GOV-008 amendments do not flow in unless the owner adopts them. Staleness is an owner-visible choice, not an accident.
- **Inheritance risk: low.** Only explicitly adopted provisions enter Lythora authority.
- **Conflict resolution: by adoption decision.** Each adopted provision is recorded with its Lythora adaptation; conflicts are resolved at adoption, before the provision has effect.
- **Future assignments: no format change**; adopted provisions become part of the Lythora record set.
- **Additional decisions/documentation needed:** one owner decision per adopted provision (or one consolidated adoption decision with an enumerated schedule), plus Lythora decision records carrying the adopted Lythora wording, scope, applicability, and any adaptation. Option B is not the only option requiring documentation beyond this brief: Option A requires one explicit owner decision record, and Option C requires a substantially more extensive incorporation framework (see Option C below).
- **Disadvantages/risks:** (i) Adoption effort buys the least if the chosen provisions merely duplicate what Lythora already has (the extracts are largely congruent with existing records); (ii) partial adoption can create a false sense of coverage if agents over-read it.

#### Option C — Incorporation by reference

- **What it means:** The owner formally adopts AIE-GOV-008 as a referenced Lythora governance source, subject to an explicit rule for version pinning, amendments, supersession, conflicts, and withdrawal.
- **Governance clarity: lowest.** A Lythora rule's authority would depend on an external document, in the owner's Library, under a different project's governing authority (AIE-GOV-001), whose amendment cycle Lythora does not control. Determining what governs Lythora requires looking outside Lythora's repository.
- **Consistency: uncertain.** AIE-GOV-008's extracts are consistent with Lythora records on the examined points, but the full document is unexamined: incorporating it imports every unexamined provision by default, including any that conflict with Lythora's accepted records (e.g. the `review` branch publication pattern, the orphan-`app` strategy, and the `OI-008-5` staging-area model all differ in form from Lythora's current practice).
- **Duplication/maintenance burden: highest.** Lythora would need to pin a version, track supersession (V03.3 → V03.4 already happened), monitor amendments, and maintain a conflict-resolution register.
- **Version/amendment implications: severe.** AIE-GOV-008 amendments could change Lythora's effective rules without a Lythora decision, unless version pinning is absolute — and pinning freezes Lythora on a stale external version, which is its own governance smell.
- **Inheritance risk: highest.** Every provision of the source, examined or not, becomes Lythora-relevant. Agents reading the Library document could treat unadopted-by-Lythora provisions as binding (the exact error the M0.5.9.1 correction was written to prevent).
- **Conflict resolution: requires a new, explicit rule** — e.g. Lythora records prevail over incorporated provisions on conflict — which is itself a new governance construct the records do not currently contain.
- **Future assignments: would need AIE-GOV-008 applicability checks** in every assignment, plus access to the Library document (which is not in the repository) — a recurring availability failure mode.
- **Additional decisions/documentation needed:** the incorporation decision, a version-pinning rule, a conflict-resolution rule, a withdrawal rule, and an access/availability plan for the source.
- **Disadvantages/risks:** (i) Imports unexamined content; (ii) externalizes authority to another project's hierarchy; (iii) the source's own integrity controls are open (OI-008-5) — incorporating a policy whose own technical controls are unverified imports that gap into Lythora.

#### Is a different option warranted by the inspected records?

No. The inspected records support exactly the three options the assignment defines. Nothing in Lythora's records suggests a fourth structure (e.g. dual governance with a precedence clause between two *adopted* hierarchies) is warranted; such a structure would be Option C with extra machinery and the same defects.

### 3.3 Recommendation — Decision A

**Recommendation: Option A (retain as a non-binding cross-project reference), with Option B available later only if the owner identifies a specific provision that Lythora genuinely lacks.**

Rationale, from the inspected Lythora records:

1. **The extracts largely duplicate what Lythora already has.** Owner-only decision authority (S1 §4.1; addendum §B), assignment-scoped side effects (S1 §4.3; addendum §C), the five-status model (S1 §4.5; addendum §F), and the "no self-approval" rule are all already Lythora records. Adoption would formalize congruence, not fill a gap.
2. **Option B's benefit is narrow.** Three areas are potential candidates for selective adoption: (i) the §3.1 twelve-item assignment minimum; (ii) the §3.3 default permission matrix in more granular form; and (iii) the §2.4 integrator role, which no Lythora record currently defines (see the role-gap note, §4.3). The §2.3 independent reviewer is functionally comparable to Lythora's M0.4 Reviewer, though the Lythora role has a narrower documented scope. If the owner values any of the three areas, adopting them specifically (as Lythora decisions with their own wording) is cheap and clean; adopting the whole hierarchy is not.
3. **Option C's costs are structural, not cosmetic.** External authority, unexamined content, version drift, and an open integrity-control item (OI-008-5) in the source itself. The M0.5.9.1 correction exists precisely because treating an approved-elsewhere document as Lythora authority by default is an error; incorporation by reference institutionalizes that error.
4. **Option A preserves the current state**, which the traceability record already states correctly (S2 §2.1). Its documentation burden is the lightest of the three: one explicit owner decision record selecting Option A, and no additional policy instrument or incorporation framework. The interim treatment does not become a formal owner decision merely through silence.

**Exact owner action required to make the decision effective:** one explicit statement selecting (a), (b), or (c) — e.g. "AIE-GOV-008 V03.4 is retained as a non-binding cross-project reference only" — recorded in a Lythora decision record. If (b), the owner additionally names the adopted provisions and their Lythora wording. If (c), the owner additionally defines pinning, amendment, supersession, conflict, and withdrawal rules.

**Follow-on documentation after the owner decides:** (a) **an explicit owner decision record** selecting Option A and stating that AIE-GOV-008 V03.4 is retained as a non-binding cross-project reference (the current interim treatment becomes formally recorded, not merely preserved by default); (b) one adoption record per adopted provision (or one consolidated adoption record with an enumerated schedule); (c) an incorporation-rule document plus a conflict-resolution register — none of which exist now and none of which this brief creates.

## 4. Decision B — Authorization Boundary Addendum disposition

### 4.1 What the draft actually is (confirmed facts)

The draft (S1, `Lythora_M0.5.9_Authorization_Boundary_Addendum_DRAFT.md`, as corrected by M0.5.9.1 and M0.5.9.2) is a nine-section consolidation (A–I): purpose/precedence; authority model; assignment authorization requirements; permitted work vs prohibited side effects; scope/expiration; five-status model; clean-room/provenance boundary; escalation/stop conditions; explicit non-authorization statement. Every substantive provision traces to an inspected Lythora record or owner instruction (S2 mapping, verified in this brief's source review). The draft has been accepted as a work product (M0.5.9.1, M0.5.9.2 publications to `review` were authorized for that purpose); it is **not** approved as policy.

### 4.2 Evaluation

**Does it genuinely consolidate existing boundaries? Yes.** The traceability mapping (S2) shows each provision sourced to an inspected record or the assignment: the authority model to S1 §4.1 plus the recurring owner-decision pattern in S5–S7; the assignment requirements to S1 §4.3; scope/expiration to S1 §4.4 verbatim; the status model to S1 §4.5; clean-room to S2 §§1–2 and S10; stop conditions to S1 §7/§9 patterns; the non-authorization statement to S1's header and S4's status line. Nothing in the draft invents a boundary that Lythora records do not already state; the two AIE-GOV-008 "alignment" rows are explicitly labelled consistent-but-not-adopted.

**Does any provision introduce a new standing rule? Three narrow places.** (i) §H's six stop conditions generalize the assignment's specific stop conditions into a standing rule — flagged by the draft itself as proposed clarification. (ii) §D's examples (drafting ≠ committing/publishing; acceptance ≠ implementing) are illustrative applications of S1 §4.3/§8, not new rules. (iii) §F's table formats the five statuses as a standing definition — again, verbatim from S1 §4.5. None of the three expands authority; all three are *clarifications* of existing owner instructions. The acceptance record (S3 §4) already flagged exactly these three items for owner confirmation.

**Should §H's six stop conditions become standing requirements?** The underlying behaviour (stop and report on ambiguity, new side effects, conflicts, missing/contradictory sources, licensing concerns, boundary crossings) is already the operating pattern in every milestone assignment's stop conditions (verified: M0.5.7 §9, M0.5.3/M0.5.5 stop-condition sections in the assignment texts). Making them standing *formalizes* what assignments already demand, reducing per-assignment drafting error. Risk of adopting them is low; risk of *not* adopting them is that each future assignment re-derives them. Recommendation: adopt, as drafted.

**Are §D's examples sufficiently precise?** Yes. Each example maps one activity class to a distinct authorization requirement and is anchored in S1 §4.3/§8. No example overstates or understates the principle. No change recommended.

**Should §F's five-status table become a standing definition?** Yes. The five statuses come verbatim from S1 §4.5, and the table prevents the conflation the whole governance chain exists to avoid (accepted ≠ approved ≠ authorized). The M0.5.x decision records already use this vocabulary in practice ("None new; none inferred", "draft for owner review, not an owner-approved decision"). Adoption merely makes explicit what is already done.

**Is §A's precedence language correct and sufficient?** Yes, as corrected by M0.5.9.1 into three tiers: existing owner-approved Lythora decisions/records govern; the addendum has no effect until approved; AIE-GOV-008 is neither parent nor governing authority by default. This is the conservative reading and the only one consistent with the inspected records. One residual judgment (flagged in S3 §4.4): if the owner intends approval to *replace* scattered boundary statements, that is a deliberate change requiring explicit owner action — the draft correctly does not propose it. **Sufficient as drafted; no change recommended.**

**Do §G's clean-room provisions preserve the actual historical record?** Yes. §G.4 states plainly that the M0.2/M0.3 audits did inspect inherited Glint source for provenance and replacement planning; §G.5 states that documenting the boundary does not complete or legally establish clean-room implementation; §G.6 retains the M0.3 inventory (255 remove-or-replace files) as the authoritative classification. These match S10 and the M0.4 governance report's §5 non-claims. No change recommended.

**Is the publication-status wording now accurate?** Yes. The header, §I, closing sentence, traceability §4, and acceptance §1/§5 all distinguish review-branch publication (authorized under M0.5.9.1, completed at `e10346d`, as amended by M0.5.9.2) from authoritative governance publication/adoption (NOT AUTHORIZED) and from owner approval (NOT GRANTED). The M0.5.9.2 correction eliminated the last stale phrasings; no further wording change is required by the records inspected.

**Should the addendum remain separate from any broader governance-policy adoption decision?** Yes. The addendum consolidates *Lythora's own* boundaries; AIE-GOV-008 adoption (Decision A) is a separate question about an *external* source. Coupling them would force the owner to decide both at once, and approving the addendum on its own merits is cleaner than making it hostage to the AIE-GOV-008 question (see §5).

### 4.3 Role-gap note (reviewer and integrator, M0.5.10.1)

AIE-GOV-008 §2.3 defines an independent reviewer whose findings and evidence are advisory only, and §2.4 defines an integrator who combines approved work within an owner-authorized assignment and resolves only implementation details already determined by approved requirements, referring ambiguity/conflicts/direction changes to the owner. Lythora's M0.4 Clean-Room Implementation Governance §4 lists Spec author, Implementation agent, Behavioural observer, and Reviewer (runs §3 checks; independent of implementation): the Reviewer role is equivalent in function (independent, non-approving), but the terminology differs. **No Lythora record defines an integrator role**: a full search of the report set for "integrator" returns only the M0.5.10 brief and the M0.5.9 traceability alignment row. Parallel work exists in the M0.4 roadmap (M2/M3/M4 parallel tracks) and a separate behavioural-observer role, but no record assigns an integration/combination responsibility to a named role. This is a possible governance-design gap. It does not change the Decision A recommendation: the gap is an argument for Option B selective adoption of the integrator provision only if the owner names it explicitly (see §8 step 2), and it is not a reason to import the whole AIE-GOV-008 role model. No role is imported by default in this brief.

**Option A — Approve the addendum substantially as drafted.**
- *What it means:* the owner accepts the addendum's current wording as it stands, including the four flagged matters, without individually resolving them. No textual change occurs; the approval decision record is the only follow-on document.
- *Advantages:* one decision, immediate consolidation, no re-drafting cost; every provision already traced.
- *Disadvantages:* the §H generalization, §D examples, §F table, and §A precedence reading are adopted without individual owner review of their standing-rule character (they are flagged in S3 §4 for confirmation; approving as-is accepts the flagged wording as written, without the owner having individually considered each one, including the "replace" alternative flagged in S3 §4.4).
- *Consequences:* the addendum becomes the single enforceable boundary document; future assignments cite it; Decision A becomes fully separable (§5). Option A does not record that the four flagged matters were individually resolved: they were accepted as written, not individually decided.

**Option B — Approve after explicit resolution of the four flagged matters.**
- *Advantages:* the owner resolves the four flagged matters with full knowledge: confirming, narrowing, or directing a specific amendment for each, and the result is an approved policy whose standing rules were individually considered.
- *Disadvantages:* if any matter is directed as an amendment, a follow-on narrow correction is needed before final approval (a rewrite is not required); approval is therefore delayed only where amendments are directed, not where all four matters are confirmed.
- *Consequences:* same end state as Option A, with the four flagged matters individually resolved. If all four resolutions are confirmations, no text changes occur and the addendum becomes effective unchanged under the explicit owner decision record.
- *The four flagged matters (narrow, from S3 §4):* (1) §H: confirm or narrow the six stop conditions as standing requirements, or direct a specific amendment; (2) §D: confirm the examples do not over/under-state, or direct a specific amendment; (3) §F: confirm the status table as a standing definition, or direct a specific amendment; (4) §A: confirm the conservative supplementary reading, or explicitly direct replacement/supersession treatment.

**Option C — Retain it as a non-authoritative reference document and do not adopt it as policy.**
- *Advantages:* zero risk of importing unintended standing rules; the consolidation remains useful as a lookup while Lythora's real boundary continues to live in the milestone records and assignments.
- *Disadvantages:* the consolidation value is only partially realized (agents still reconstruct boundaries from history); the §H generalization and §F table never become standing; every future assignment re-derives the boundary.
- *Consequences:* no follow-on documentation needed; the draft stays DRAFT indefinitely, which is itself a governance smell (a permanent "proposed" document).
- *Risks:* low. Nothing bad happens if it is never adopted.

**Option D — Reject or withdraw the addendum.**
- *Advantages:* cleanest possible outcome if the owner judges the consolidation a net liability.
- *Disadvantages:* destroys a verified, source-traced consolidation that cost real work to build; loses the §H/§F formalization; forces future agents to reconstruct the boundary from nine milestones' worth of records — the exact failure mode the draft was written to prevent.
- *Consequences:* the boundary reverts to being distributed across records and assignments; no follow-on documentation; the M0.5.9 deliverable is preserved as a rejected proposal in history.

**Completion-method note:** recording all four flagged-matter resolutions (confirmations and amendments alike) in the approval record, sometimes labelled "Option B′" in earlier drafts, is a method for completing Option B, not a fifth disposition. It is not independently selectable; the Decision B dispositions are A, B, C, and D only.

### 4.4 Recommendation — Decision B

**Recommendation: Option B (approve after explicit resolution of the four flagged matters), with the resolutions confined to the four flagged items in S3 §4.**

Rationale, based on the inspected records:

1. **The draft is sound.** Every provision traces to an inspected Lythora record or owner instruction (S2 mapping verified against the actual files). Approving it as-is (Option A) is defensible, but the draft itself flagged §H, §D, §F, and §A for owner confirmation — approving without addressing those flags would approve standing rules the owner has not individually considered.
2. **The required resolutions are narrow.** Four short decisions (§H confirm/narrow, §D confirm, §F confirm, §A confirm-or-replace-intent). Each may be a confirmation (no text change) or a directed narrow amendment; none requires a rewrite, and the M0.5.9.1/M0.5.9.2 correction pattern shows these are one-sentence decisions.
3. **Option C's cost is real but bounded; Option D's cost is real and larger.** The consolidation is genuinely useful (S2's mapping is the strongest evidence: 255-file inventory, three-tier precedence, five-status model). Rejecting it discards verified work for no governance gain.
4. **Separability from Decision A** (§5) means the addendum can be approved on its own merits without waiting for the AIE-GOV-008 question.

**Exact owner action required to make the decision effective:** one explicit statement selecting Option B, recording the four flagged-item resolutions (§H confirm/narrow; §D confirm; §F confirm; §A conservative reading, or replace-intent). Each resolution is a confirmation (no text change) or a directed narrow amendment. Approval then makes the addendum effective as Lythora governance policy, and the M0.5.9.1/M0.5.9.2 publication-state wording remains accurate (draft — approved).

**Follow-on documentation after the owner decides (Option B):** (i) a short owner approval record (decision, date, the four item resolutions); (ii) only if any §H/§D/§F/§A wording changes are directed, a narrow correction milestone applying those edits to the addendum and re-publishing it to "review" before final approval of the amended text; (iii) no other follow-on required. If all four resolutions are confirmations, no text change occurs and step (ii) does not arise. If the owner chooses Option A instead, follow-on is a single approval record only.

**Confirmation versus amendment (moved to Decision B by M0.5.10.2; first added by M0.5.10.1).** Option B does not require textual amendments in every case. Each of the four flagged matters may be resolved through explicit owner confirmation, a directed narrow amendment, or a combination. If all four are confirmed without textual amendment, the existing addendum may be approved unchanged through an explicit owner decision record. If the owner directs textual amendments, those changes must be drafted and reviewed before approval of the amended text. The owner must explicitly resolve all four matters: a bare `approve` that leaves the flagged matters unresolved is insufficient. Option B′ is not a separate disposition: it is Option B completed by recording all four resolutions in the approval record (confirmations and amendments alike).

**This recommendation is not a decision.** The owner decides.

## 5. Interaction between the two decisions

**The decisions are independent. Neither must wait for the other.**

- **The addendum can be approved without adopting AIE-GOV-008.** Evidence: the addendum's three-tier precedence already treats AIE-GOV-008 as a non-binding cross-project reference (Decision B analysis, §4.2—§4.4), and every operative provision traces to a Lythora record or owner instruction. Approving the addendum leaves AIE-GOV-008's status exactly as it is now (open, reference only).
- **AIE-GOV-008 can be selectively adopted without approving the addendum.** Option B for Decision A requires only owner decisions naming provisions, recorded as Lythora decisions; the addendum's draft status is irrelevant to that. (Conversely, Option C incorporation would need its own conflict-resolution rule — it does not need the addendum first.)
- **Incorporation by reference (Decision A, Option C) would require changes to the addendum's precedence language** — specifically, tier 3 would need a version-pinning, amendment, supersession, conflict, and withdrawal rule, and tier 1 would need a carve-out for incorporated provisions. That is a genuine dependency in one direction only: Option C (A) needs §A rewritten; Option A/B (B) do not need Decision A.
- **Should the owner decide AIE-GOV-008 applicability before approving the addendum?** No. The addendum's §A already handles the undecided state correctly (three tiers, open decision recorded). Approving the addendum first removes the largest open question from the boundary and leaves only the AIE-GOV-008 question outstanding, which is cleaner than the reverse. (If the owner prefers, deciding A first is also harmless: selective adoption (Decision A, Option B) does not change the addendum's operative provisions.)
- **Neither decision creates any implementation authorization.** Approving the addendum makes it *policy*, not permission; adopting AIE-GOV-008 provisions likewise grants no activity. Every future assignment still authorizes its own scope (§C of the addendum, S1 §4.3). Both decisions are governance dispositions, not work authorizations. M0.6 and all implementation remain unauthorized by either decision.

**No manufactured dependency exists between Decisions A and B except the one-direction Option-C-precedence point above.**
## 6. Unchanged risks and deferrals

Carried forward exactly as recorded; this brief changes no status:

- **DIRECTED-BROADCAST RESIDUAL RISK: UNACCEPTED — PENDING EXPLICIT OWNER APPROVAL** (S7 status line 5; preserved verbatim through M0.5.9.1, M0.5.9.2, and M0.5.8).
- Deferred owner decisions (S5 §2, S6 §2, S7 §7, S3 §5): code-signing certificate budget (first Windows release); Apple developer account (macOS milestone); store packaging (indefinite); `LICENSE` copyright-holder string (clean-room completion); conditional encoder-licensing decision (on M-L1 gate failure).
- All runtime, implementation, generator, and CI gates recorded through M0.5.8 remain open (S6 §6, M0.5.7/M0.5.8 open-gates reports).

**Product-delivery continuity (unchanged).** The M0.4 implementation roadmap remains the accepted execution baseline: M0 repository/toolchain bootstrap, M1 early Linux WebKitGTK MSE prototype gate, M2 core shell and persistence, M3 media server and FFmpeg manager, M4 playback core, M5 subtitles and tracks, M6 home/library, M7 YouTube integration, M8 Windows packaging and release candidate, M9 Linux packaging and gate, M10 update infrastructure, M11 macOS only after the Linux release gate. Windows is first, Linux second, macOS third; the Linux release gate precedes any macOS release. Governance disposition is not a substitute for implementation, and this brief does not authorize M0.6 or any implementation milestone, which requires its own explicit owner authorization.
- This brief makes none of these decisions part of Decisions A or B; no genuine dependency was established by the records.

## 7. Owner decision record template

Complete one block per decision. Leave unselected options blank. The owner signs by stating the selection in a message or record; this brief does not select anything.

### Decision A — AIE-GOV-008 V03.4 applicability to Lythora

| Option | Meaning | Owner mark |
|---|---|---|
| A — Non-binding cross-project reference | AIE-GOV-008 remains an approved Autonomous AI Entity policy. Lythora may refer to it as an example/consistency reference only; it governs nothing in Lythora. | ☐ Selected / ☐ Not selected |
| B — Selective adoption | Owner explicitly adopts the named provisions below as Lythora owner decisions (scope, wording, applicability, adaptation recorded per provision). | ☐ Selected / ☐ Not selected |
| C — Incorporation by reference | Owner formally adopts AIE-GOV-008 as a referenced Lythora governance source, with the pinning/amendment/supersession/conflict/withdrawal rules recorded in the decision. | ☐ Selected / ☐ Not selected |
| Other (specify) | | ☐ Selected / ☐ Not selected |

**If B selected, adopted provisions:** [owner to list exact sections/provisions, Lythora wording, scope, and adaptations — no provision is adopted by this brief].

**If C selected, rules required before effectiveness:** version pinning (☐), amendment rule (☐), supersession rule (☐), conflict-resolution rule (☐), withdrawal rule (☐), source-availability/access plan (☐).

**Decision A record:** Owner: __________ · Date: __________ · Decision: __________ · Follow-on documentation authorized: __________.

### Decision B — Authorization Boundary Addendum disposition

| Option | Meaning | Owner mark |
|---|---|---|
| A — Approve substantially as drafted | The addendum becomes effective Lythora policy as written. | ☐ Selected / ☐ Not selected |
| B — Approve after explicit resolution of the four flagged matters | The addendum becomes effective, subject to the four flagged-item resolutions below (confirmations or directed amendments). | "" Selected / "" Not selected |
| C — Retain as non-authoritative reference; do not adopt as policy | The draft stays DRAFT indefinitely; no policy effect. | ☐ Selected / ☐ Not selected |
| D — Reject or withdraw | The addendum is rejected/withdrawn; the boundary remains distributed across existing records. | ☐ Selected / ☐ Not selected |
| Other (specify) | | ☐ Selected / ☐ Not selected |

**If B selected, the four flagged-item decisions:**

1. §H six stop conditions as standing requirements: ☐ confirm ☐ narrow (specify) ☐ reject.
2. §D examples sufficient: ☐ confirm ☐ amend (specify).
3. §F five-status table as standing definition: ☐ confirm ☐ amend (specify).
4. §A precedence: ☐ conservative reading (existing records govern) ☐ approval replaces scattered boundary statements (deliberate change).

**Decision B record:** Owner: __________ · Date: __________ · Decision: __________ · Follow-on documentation authorized: __________.

## 8. Required follow-on steps after the owner decides

1. **Record the decision(s).** One owner decision record per decision, using §7's template, stating the option selected and (for B) the four item decisions, or (for A-Option-B/C) the adopted provisions or incorporation rules.
2. **Decision A, Option B:** draft the adoption record(s) for the named provisions only, **including role provisions only where the owner explicitly names them** (see the role-gap note in §4.3: no role is imported by default); publish to `review` as documentation; do not import AIE-GOV-008 text beyond the supplied extracts without a new owner authorization to do so.
3. **Decision A, Option C:** draft the incorporation-rule document (pinning, amendments, supersession, conflicts, withdrawal); only then make AIE-GOV-008 effective for Lythora.
4. **Decision A, Option A:** no follow-on documentation required beyond the decision record; the existing S2 §2.1 classification already states the position.
5. **Decision B, Option A:** record approval; no text change; the addendum becomes effective policy as drafted.
6. **Decision B, Option B:** record the four flagged-item resolutions (confirmations or directed amendments); if any amendment is directed, apply it as a narrow correction milestone (one or two sentences per item) and re-publish the corrected addendum to "review" before final approval of the amended text; record the approval.
7. **Decision B, Option C:** no further action beyond the decision record (the draft stays DRAFT indefinitely).
8. **Decision B, Option D:** record the rejection/withdrawal; no further documentation.
9. **Either decision:** no implementation, M0.6, or other milestone is authorized by the decision alone; each future assignment still authorizes its own scope.

## 9. Explicit non-authorization statement

This brief is **ADVISORY — NOT AN OWNER DECISION. NOT A GOVERNANCE POLICY. NOT AN IMPLEMENTATION AUTHORIZATION.** It decides nothing. It does not approve, adopt, amend, reject, or withdraw anything. It grants no authority to implement, publish, modify, or deploy. Publication of this brief to `review` (authorized by the M0.5.10 assignment §11, to the single specified path only) changes no decision, risk, or gate status. The owner decides Decisions A and B; this brief only organizes them.

## 10. Limitations

1. AIE-GOV-008 analysis is confined to the extracts supplied in the M0.5.9.1 assignment (§4). Unsupplied sections were not examined and no claim is made about them. If the owner adopts any option other than A, the first follow-on task is obtaining the full source text through an owner-authorized channel — this brief does not assume access.
2. The orphan-`app` approval's evidence trail had a documentation gap (S2 cited an M0.5.3 §2 approval line that does not exist in the record; the approval is evidenced by the M0.5.3 assignment's §1 binding-decisions list). The approval is treated as established on the assignment instruction, and the S2 citation was corrected by the M0.5.10.1 correction (published at 6544d977); the historical mis-citation is recorded above, not erased.
3. Recommendations are interpretations of the inspected records, labelled as such. Where the records were silent (e.g. whether §H's generalization should be narrowed), the brief presents both readings and recommends the conservative one — it does not present its preference as the owner's.
4. This brief makes no legal conclusions about clean-room status, copyright, or licensing.