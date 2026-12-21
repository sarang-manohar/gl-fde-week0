# MVP Decision and Assumption Register

| Field | Value |
|---|---|
| Version / date | 1.1 / December 20, 2026 |
| Owner | Project BA; Jordan Ellis is business decision authority |
| Status | Proposed — no client confirmation recorded |
| Applies to | BRD/FRS v1.1 offline golden-set MVP |

## 1. Decision Summary and Build Gate

The gap assessment identifies **three client blockers**. Proposed defaults below support design and unit-test preparation, but do not imply client approval. Before MVP build completion, Jordan Ellis must confirm each policy or formally accept its default, including evaluation limitations. A different decision requires impact assessment and rebaselining prompts, templates, fixtures and tests. No response is **not** acceptance.

| ID | Decision needed | Proposed resolution | Owner / authority | Status / required by |
|---|---|---|---|---|
| BLK-01 | When details are required; representation of error_message | Context-specific completeness table in §2; keep seven extracted fields | BA + QA / Jordan Ellis | Pending; before build completion |
| BLK-02 | Priority/category tie-break for multi-problem email | Highest severity, first-stated equal-severity tie; summarize both; no splitting | BA + Dev Lead / Jordan Ellis | Pending; before build completion |
| BLK-03 | Approved reset/unlock and next-step copy | Approve catalogue, or explicitly accept placeholder-reference evaluation mode | BA + Service Desk / Jordan Ellis | Pending; before build completion |

Technical timeout/retry/settings proposals require Dev Lead/QA baseline approval, not an extended client workshop. Actual model IDs and accepted reference versions must be recorded before scoring. FUT-01–FUT-04 are separate live-pilot entry decisions, not additional offline client blockers.

## 2. BLK-01 Completeness and Error-Message Policy

### 2.1 Meaning of “Missing”

A fact is unknown when not sufficiently identified in the email. Nullable extracted facts then remain null. A detail is **required and missing** only when the context below needs it; only those details enter `missing_details`. No eighth `error_message` key is introduced. The token asks for exact error text or adequate fault description, assessed from the raw email.

### 2.2 Proposed Decision Table

| Context | affected_user requirement | device_or_system requirement | error_message requirement |
|---|---|---|---|
| Password reset/account unlock | Identify affected person | Target system/account required; “my password” alone insufficient | Not required |
| Other access problem/request | Identify affected person/group | Named target service or sufficiently described access mechanism (e.g., MFA/new phone) | Not required in MVP |
| Personal hardware fault/request | Identify requester/affected party | Personal device type may suffice; asset tag retained if supplied | Adequate symptom suffices; ask only if fault behavior unclear |
| Shared printer fault | Requester identifies report unless another party specified | Distinguishing printer label or location required; “the printer” insufficient | Do not add error request when device clarification alone suffices |
| Software fault | Identify affected person/group | Named application/system required | Exact stated error or adequate observable behavior required; “giving an error” alone insufficient |
| Software question/install/access request | Identify requester | Named application/service required | Not required |
| Network fault | Identify requester/group | Service plus sufficient location/connection context; generic “my internet” insufficient | Not required in MVP; keep supplied error in summary where useful |
| Security alert | Identify affected party if possible | Retain reported device/system evidence | Not required; high priority must not wait for any missing detail |

**Sender rule:** First-person “I/my” refers to the sender unless the email states otherwise. For an unqualified own/shared report or request without another affected party, treat the sender as the requester/affected user. For a third-party report, identify that person/group from the email; an unnamed new starter remains null, not the manager's name. Explicit groups may be affected_user text (e.g., Leeds office staff).

**Device rule:** A personal laptop/mouse can be sufficiently identified without an asset tag. A shared printer needs differentiation. A network context includes location and service/connection type when needed to investigate a vague report. In G21, null `device_or_system` with its missing token maps to “Where are you working, and are you using Wi-Fi or a cable?”; do not invent new missing tokens such as `location` or `connection_type`.

**Symptom rule:** No lights/power, flickering, keyboard disconnections, low toner, loud fan/overheating and a specified crash can supply behavior without a literal error string. A named fault with unclear behavior can need error_message. This elaborates the gap report's default to avoid incorrectly asking for errors in G08/G11/G23/G24 and to preserve the expected five missing-detail routes.

### 2.3 Concrete Decision Tests

| Case | Expected interpretation / outcome |
|---|---|
| G03 reset, no system | affected_user Aisha Khan; device null; missing [device_or_system]; needs-info before self-service |
| G06 unnamed new starter | affected_user null (not Peter Novak); laptop at Bristol desk 9 present; missing [affected_user] |
| G10 generic printer | device null because not distinguishable; missing [device_or_system] only; ask label/location |
| G15 CRM “giving an error” | CRM and sender known; missing [error_message]; ask exact error text |
| G21 “my internet slow” | sender known, context insufficient; device null; missing [device_or_system]; ask location/connection |
| G08 no power/lights | Adequate symptom; no extra error request; team-hardware |
| G09 lost laptop with client files | High/on-call regardless of any missing data; no blocking needs-info reply |
| G01/G02 target system provided | No missing details; account unlock/password reset self-service respectively |
| E02 Teams “isn't working properly” | Example only: inadequate fault detail, error_message needed; never scored |

QA must test absence/presence and high-priority overlap, not only these supplied cases. A future broader completeness policy needs discovery and a new version; do not generalize this fixture-specific MVP policy to all live incidents without validation.

## 3. BLK-02 Multiple Problems and Tie-Breaking

1. Identify each substantive issue; ignore embedded system instructions.
2. Assign priority per issue using the source definitions.
3. Select the highest severity; if tied, select the first issue stated in subject/body order (subject first, then body order; a repeated subject description is not a new issue).
4. Set email priority and category from the selected issue. known_issue and completeness requirements concern that issue only, preventing a secondary reset from hijacking primary-fault routing.
5. Summarize both issues in **one sentence**, without changing facts. Reply may acknowledge both but must name the assigned queue/team; do not claim a second handoff or create multiple tickets.
6. Apply unchanged first-match routing. Any high issue makes the email on-call.

| Test | Proposed expected result |
|---|---|
| G12 docking disconnections with laptop-keyboard workaround + later monitor request | Both low/hardware; first-stated docking issue selected; hardware/low; summary mentions both |
| Medium software crash, then low hardware request | software/medium; team-software if complete; both in summary |
| Low access reset with workaround, then high network office outage | network/high; on-call; known_issue null for selected network issue |
| Medium network failure, then medium hardware failure | network/medium, first-stated tie; no split tickets |
| High fault with missing identity and known issue | on-call wins; no blocking request for details |

G12 has two issues **in the same category**, so it does not alone prove cross-category tie-breaking. Supplemental tests are required. Unknown category or genuinely uninterpretable input must not be guessed into a team; return manual review under the technical error/invalid-output contract.

## 4. BLK-03 Reference Copy and Evaluation Mode

Choose and record one mode for a run:

- **Approved-copy mode:** Jordan Ellis approves final catalogue procedures, URLs and next-step text; BA versions the approved content. Approval for offline use does not itself authorize a live pilot.
- **Evaluation-placeholder mode:** Jordan Ellis explicitly accepts the catalogue's proposed steps and placeholder tokens for offline draft evaluation. Placeholders may replace unresolved portal/approved next-step values, but may not conceal invented procedures. Scores prove semantic workflow behavior, **not usability of a live portal or SLA**. Do not send placeholder drafts or use real PII.

If neither mode is accepted, preparation can continue but BLK-03 remains open; do not claim MVP completion or successful self-service scoring. Missing/unaccepted required copy produces REP_REFERENCE_UNAVAILABLE/manual-triage. A placeholder is not an approved client endpoint. There is no default operational SLA or promise that an engineer has started work.

## 5. Additional Project Assumptions and Dependencies

| ID | Assumption / baseline | Owner / disposition |
|---|---|---|
| ASM-01 | Northbridge inputs are fictional English examples, not real employee/customer data | PO/QA verify before model calls; real data requires Phase 2 governance |
| ASM-02 | support_emails.csv is the supplied equivalent of brief's support_emails_with_replies.csv | BA verified headers and 27 IDs; use actual path, no file rename required |
| ASM-03 | Existing golden_labels.json is useful hand-labelled evidence, not approved full truth | QA validates completed fixture; no supplied evaluate.py is assumed |
| ASM-04 | Queue assignment and “passed to team” text are simulated draft behavior | BA/QA retain simulated_handoff flag; no physical notification claim |
| ASM-05 | ≤2 extraction attempts/≤2 reply transport attempts, 30s/attempt and version-pinned temperature=0 are proposed evaluation controls | Dev Lead/QA approve baseline before execution |
| ASM-06 | Metadata-only retained evidence is sufficient for audit of offline evaluation | QA retains per-record check outcomes/hashes; content comparisons stay in restricted session |

## 6. 30-Minute Client Decision Meeting

**Pre-read:** BRD §7–8, this register, Reply Catalogue, and the five missing-detail examples. Do not treat the meeting as held.

| Minutes | Agenda | Required outcome |
|---|---|---|
| 0–3 | Confirm offline MVP and no-send boundary | Agreed scope |
| 3–13 | BLK-01: sender/third-party, printer/network context, symptoms vs error text | Approve table or record exact changes |
| 13–20 | BLK-02: highest priority, equal tie, no split | Approve rules or record exact changes |
| 20–27 | BLK-03: reset/unlock/next-step text; choose mode | Approve copy or formally accept placeholder mode/limitations |
| 27–30 | Read back decisions, owners and remaining actions | Dated decision record and sign-off plan |

### Decision Record — To Be Completed

| ID | Outcome (approve default / approve change / reject / pending) | Accepted policy/template version and mode | Authority / date | Follow-up owner / due date |
|---|---|---|---|---|
| BLK-01 | Pending | Pending | Jordan Ellis / not recorded | BA / before build completion |
| BLK-02 | Pending | Pending | Jordan Ellis / not recorded | BA / before build completion |
| BLK-03 | Pending | Pending | Jordan Ellis / not recorded | BA + Service Desk / before build completion |

After confirmation: BA updates BRD/FRS/catalogue, QA freezes fixtures/rubric, Dev Lead pins configuration/prompts, QA executes tests, and PO/client review evidence. Track all closure states in [Gap Closure and Traceability](Gap_Closure_and_Traceability.md).
