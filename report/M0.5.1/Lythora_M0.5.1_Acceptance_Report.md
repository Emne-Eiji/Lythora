# Lythora M0.5.1 — Acceptance Report

**Date:** 2026-12-24 · **Operator:** Saffron (Perch) · Assignment: Implementation Contract Corrections (post-review). Documentation and research only.

## 1. Scope and methodology

M0.5.1 corrects the blocking defects and technical gaps identified in the substantive review of M0.5. Method: re-read the affected M0.5 contracts; verify each defect against the published text; research the corrections against authoritative references (RFCs, HTML Standard, MDN, OWASP, FFmpeg official licensing/external-library docs); write complete superseding contracts; publish to `review` per authorization. No builds, installs, or runtime validation were performed (none permitted); every runtime-dependent claim is declared as such and scheduled for M-L1.

## 2. Deliverable inventory (seven files, `report/M0.5.1/`)

1. `Lythora_M0.5.1_Playback_Rate_Contract.md`
2. `Lythora_M0.5.1_Remote_Stream_and_Media_Server_Contract.md`
3. `Lythora_M0.5.1_Linux_M-L1_Acceptance_Contract.md`
4. `Lythora_M0.5.1_Dependency_Distribution_Compliance.md`
5. `Lythora_M0.5.1_Decision_Record.md`
6. `Lythora_M0.5.1_M0.5_Correction_Traceability.md`
7. `Lythora_M0.5.1_Acceptance_Report.md` (this document)

Each corrected contract is complete and independently readable; no fragment requires combining old and new text. M0.5 originals were not edited.

## 3. Defect dispositions

| Defect | Disposition | Where |
|---|---|---|
| A. Rate formula could slow playback above 2×; wrong clamp at 0.25× | **Resolved.** Formula corrected to `max(2.0, selectedRate)`; 11-row case table; numerical test requirements | Playback-Rate Contract §2–§8 |
| B. Header auth incompatible with `<video src>` fallback | **Resolved (design), validation scheduled.** Two-path model: fetch+bearer for remote/MSE; per-stream capability URL + Origin check for media-element paths. Rejected alternatives documented; contingency pre-decided | Remote-Stream Contract §2; Linux Contract §0/§3 |
| C. SSRF/DNS-rebinding vagueness | **Resolved.** Enforceable 8-step sequence: fail-closed mixed-answer rejection, IPv4-mapped IPv6 normalization, connect-to-validated-IP pinning (TOCTOU defence), per-hop redirect revalidation, no pooling | Remote-Stream Contract §4 |
| D. Fallback encoder licensing unspecified; remux-first unreconciled | **Resolved (design), ledger approval pending.** libx264 prohibited (GPL); libfdk_aac not adopted (LGPLv3); Variant A (libopenh264+native aac) and Variant B (libvpx+Opus, ledger-clean default) defined; remux-first restored; release-blocking condition declared | Dependency Compliance §1–§5; Linux Contract §3.0 |
| E. Range/expiry semantics underspecified | **Resolved.** Explicit `StreamCapability` states; full expiry lifecycle with retry cap, cancellation safety, stale-result guards, log hygiene | Remote-Stream Contract §5 |
| F. Cross-document consistency | **Resolved.** Traceability matrix; consistency check passed; unaffected documents explicitly listed | Traceability report §1–§3 |

## 4. Cross-document consistency results

See the Traceability report §2: rate formula, auth model, and encoder variants are stated identically across all affected documents; no conflicting values; no binding product decision reopened; M0.4 addendum and the three unaffected M0.5 documents left unmodified.

## 5. Technical references and source URLs (fetched/verified this milestone)

- HTML Standard §4.8.11 Media elements (media-element request surface; no custom-header mechanism): https://html.spec.whatwg.org/multipage/media.html#media-elements
- MDN Fetch API: https://developer.mozilla.org/en-US/docs/Web/API/Fetch_API
- MDN ReadableStream: https://developer.mozilla.org/en-US/docs/Web/API/ReadableStream
- OWASP SSRF Prevention Cheat Sheet (resolve-and-validate; connect to validated IP preserving Host/SNI; reject special-use ranges; DNS-rebinding warning): https://cheatsheetseries.owasp.org/cheatsheets/Server_Side_Request_Forgery_Prevention_Cheat_Sheet.html
- RFC 9110 / RFC 9111 (Range/206/416 semantics; RFC 7233 obsoleted): https://datatracker.ietf.org/doc/html/rfc9110 , https://datatracker.ietf.org/doc/html/rfc9111
- FFmpeg License and Legal Considerations (LGPL base; GPL parts; checklist; libx264 warning): https://ffmpeg.org/legal.html
- FFmpeg General Documentation — External libraries (x264/libx264; OpenCORE/VisualOn/Fraunhofer AAC require version3; OpenH264 constrained baseline; libvpx): https://ffmpeg.org/general.html#External-libraries
- FFmpeg main documentation (streamcopy; transcode guidance): https://ffmpeg.org/ffmpeg.html

Note: `v2.tauri.app/security/cors/` and one FFmpeg encoders page returned 404 at fetch time; no claim is made from those pages, and none were needed.

## 6. Security test specifications (summary; full lists in the Remote-Stream Contract §4/§5)

DNS-rebinding pinning fixture; mixed DNS answer rejection; IPv4-mapped IPv6 rejection; redirect-chain limits and prohibited destinations (incl. `169.254.169.254`, `fc00::1`); connection-reuse validation counting; log-redaction capture; arbitrary-registration rejection; credential-missing 404; foreign-Origin 403; capability expiry 404.

## 7. Linux test specifications (summary; full in the Linux Contract)

Track 1: 1.1–1.8 (incl. new authentication integration test). Track 2: 2.1–2.12 (incl. encoder-manifest match and capability/Origin enforcement), with §3.0 pre-run encoder verification on both targets. Release rule: per-format-per-target verification; no universal claim; encoder-blocking condition.

## 8. Remaining risks and unresolved decisions

1. **Capability-URL path unvalidated on WebKitGTK** — scheduled for M-L1 Track 2; blob-URL contingency pre-decided.
2. **OpenH264 ledger approval pending** — Variant B (WebM/VP9) is the ledger-clean default; owner input needed only if both variants fail (declared blocking condition).
3. **Crate-level licence re-verification** still pending toolchain (first implementation milestone).
4. **Pre-baseline authorship of baseline files** remains Unknown (M0.2); disposition unaffected.
5. No runtime claims were made anywhere in M0.5.1; every performance figure is an acceptance target, not a result.

## 9. Scope confirmations

- **No application implementation was performed.** All work is documentation under `report/M0.5.1/` plus publication to `review`.
- **No source or configuration files were modified.** M0.2–M0.5 reports preserved unmodified.
- **No Git history or branch changes** beyond the authorized publication commit on `review`; no `app` branch created; `main` untouched.
- **No dependencies installed, no tools installed, no builds run, no third parties contacted.**

## 10. Publication and verification details

Filled in at publication time (see the publication handoff for commit SHA, parent SHA, per-file SHA-256 verification results, and remote-state confirmations).

**M0.5.1 complete. Stopped per assignment; awaiting owner review before M0.**