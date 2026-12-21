# Business Requirements Document (BRD)

## Support Email Triage Automation System

---

| Field | Details |
|-------|---------|
| **Document Title** | Business Requirements Document – Support Email Triage Automation |
| **Version** | 1.1 |
| **Date** | December 20, 2026 |
| **Prepared By** | Business Analysis Team |
| **Client** | Northbridge Financial Services |
| **Client Contact** | Jordan Ellis, Head of IT Service Desk |
| **Status** | Revised draft — client decisions and MVP sign-off pending |
| **Source** | Business case: "Support email triage (simple)" – Dec 15, 2026; Gap Assessment Report – Dec 20, 2026 |

### Revision and authority

v1.1 addresses INC-01–INC-08 and DEP-01–DEP-06. The source brief remains the authority for business intent; this BRD defines business scope and acceptance, the FRS defines module contracts, and the supporting documents define proposed decision rules, test methods, and controls. No client approval, implementation, or evaluation result is implied. BLK-01–BLK-03 require Jordan Ellis's confirmation or documented acceptance of the proposed defaults before MVP build completion. See [Decision Register](MVP_Decision_Register.md) and [Gap Closure and Traceability](Gap_Closure_and_Traceability.md).

---

## 1. Executive Summary

Northbridge Financial Services is a fictional firm with approximately 2,400 staff. The IT Service Desk currently processes about **300 support emails per working day** manually. A service desk agent reads each email, decides which of four support teams (Access, Hardware, Software, or Network) should handle it, forwards it, and writes back to the sender.

This manual triage consumes roughly **10 agent-hours every working day** and produces suboptimal outcomes:

| Measure | Today (Manual) |
|---------|----------------|
| Emails per working day | ~300 |
| Time to read, sort, and forward one email | ~2 minutes |
| Emails sent to the wrong team first time | 18% |
| Emails missing details the team needs | 22% |
| Median time to first response | 4 hours 40 minutes |
| Wait before an urgent email reaches the on-call engineer | up to 45 minutes |

The proposed **Support Email Triage Automation System** will process static support email text, extract structured information, validate it, recommend a queue using deterministic business rules, and draft a reply for agent review. **No email is sent automatically** — a human agent reviews every draft before any later transmission. The v1 MVP is an offline evaluation against 24 golden emails; it does not connect to a live inbox, forward tickets, notify on-call, or send mail. Live pilot integration and its measured benefits are separate Phase 2 work.

---

## 2. Business Objectives

| Objective ID | Objective | Success Measure | Target |
|--------------|-----------|-----------------|--------|
| OBJ-01 | Reduce manual agent sorting effort | Agent sorting time per day | Under 2 hours (from ~10 hours) |
| OBJ-02 | Reduce time to first response | Median first response time | Under 30 minutes (from 4 hours 40 minutes) |
| OBJ-03 | Improve routing accuracy | Emails sent to the wrong team | Under 8% (from 18%) |
| OBJ-04 | Accelerate urgent email handling | Time for urgent email to reach on-call engineer | Under 5 minutes (from up to 45 minutes) |
| OBJ-05 | Handle incomplete reports accurately | Needs-info replies ask for exactly the required missing items, subject to high-priority precedence | 100% of eligible golden cases |
| OBJ-06 | Maintain 100% human-in-the-loop review | Emails sent automatically without agent review | 0% (100% review required before any send) |

OBJ-01–OBJ-04 are **post-deployment live pilot targets**, not offline MVP acceptance gates. OBJ-05 is a proposed clarification of missing-detail handling, not a claim that the tool reduces incomplete inbound submissions. The 22% measure remains a contextual baseline only.

---

## 3. Scope

### 3.1 In Scope

- **Email input:** Accept one static email text (sender, subject, body) per workflow execution from the supplied CSV or a manual test input; a test runner may iterate through the dataset.
- **Information extraction:** Use a language model to extract seven structured JSON fields from each email.
- **Validation and recovery:** Strict programmatic validation of exactly seven keys, types, enums, unique missing-detail items, and null/missing consistency; one bounded extraction retry, then an explicit `manual-triage` failure outcome rather than silent loss.
- **Routing:** Deterministic if/else rules assign the email to the correct queue (on-call, needs-info, team-access, or category team).
- **Reply drafting:** A second language model call uses raw email text, validated JSON, the routing result (including reply type), and versioned reference snippets accepted for the applicable evaluation mode.
- **Human review:** Output draft text and structured results for manual review; no sending capability or agent application is included in MVP.
- **Evaluation framework:** Compare against `Data Files/support_emails.csv` (24 golden emails G01–G24), with a companion seven-field/queue/reply-type fixture. The source brief's filename `support_emails_with_replies.csv` is an alias for this supplied file, not an additional required file.
- **Security guardrail:** Treat raw email text and model-derived content as untrusted data in both model calls. Attempts to alter priority, routing, tone, or links must be ignored.
- **Evaluation governance:** Metadata-only operational logs, versioned configuration/prompts/templates, and reproducible run reports on the fictional dataset.

### 3.2 Out of Scope

- Any email sending, physical forwarding, live on-call notification, or mailbox/ITSM integration in MVP; automatic sending without agent review remains prohibited in every phase.
- Agent review/edit/override application design (MVP provides session draft/metadata output only).
- Real-time email server connectivity (SMTP/IMAP/Graph/webhooks) in the initial build; the system operates on static email text input.
- Multi-language support beyond English.
- Mobile or desktop client applications for end users.
- Historical email archiving or long-term data retention beyond evaluation needs.

---

## 4. Stakeholders

| Stakeholder | Role | Responsibility |
|-------------|------|----------------|
| Jordan Ellis | Head of IT Service Desk, Northbridge Financial Services | Process owner; sign-off on routing logic and reply templates |
| IT Service Desk Agents | End users | Review and approve draft replies; perform manual override when needed |
| Access Team | Support queue recipient | Receives access-related tickets (password reset, account unlock) |
| Hardware Team | Support queue recipient | Receives hardware-related tickets |
| Software Team | Support queue recipient | Receives software-related tickets |
| Network Team | Support queue recipient | Receives network-related tickets |
| On-Call Engineer | Escalation contact | Receives high-priority incidents |
| Product Owner | Requirements owner | Prioritizes features; accepts final deliverables |
| QA / Testing Team | Validation | Executes acceptance criteria and golden-set evaluation |
| Development Team | Build | Implements Extract, Validate, Route, and Reply modules |

Queue-recipient responsibilities describe the intended business process for a later live pilot. In offline MVP, teams/on-call are simulated destinations; no actual tickets are forwarded or notifications sent. Agents/QA review draft outputs within the evaluation session.

---

## 5. High-Level Functional Requirements

| ID | Requirement |
|----|-------------|
| BR-FR-01 | The system shall accept an email (sender, subject, body) as input. |
| BR-FR-02 | The system shall extract seven JSON fields: `category`, `priority`, `summary`, `affected_user`, `device_or_system`, `known_issue`, and `missing_details`. |
| BR-FR-03 | The system shall enforce the strict seven-field schema and consistency rules before normal routing, retry extraction once on failure, then return a visible manual-triage outcome if unresolved. |
| BR-FR-04 | The system shall route each email using ordered if/else business rules (no model involvement in routing). |
| BR-FR-05 | The system shall draft a reply using the assigned queue and reply type, the source email, and approved/explicitly accepted evaluation reference snippets; it shall not invent procedures. |
| BR-FR-06 | The system shall require human agent review and approval before any reply is sent. |
| BR-FR-07 | Both extraction and reply generation shall ignore email instructions that attempt to alter system behavior, including priority, tone, and links. |
| BR-FR-08 | The system shall produce output suitable for comparison against the golden dataset for evaluation. |

---

## 6. High-Level Non-Functional Requirements

| ID | Requirement |
|----|-------------|
| BR-NFR-01 | **Schema validity:** 100% of golden emails must yield valid JSON with exactly seven fields within the allowed extraction attempts. Record first-attempt and final validity separately; a recovered error is visible, while a persistent fallback fails this gate. |
| BR-NFR-02 | **Routing accuracy:** At least 90% of replies must name the correct team (or on-call for high priority). |
| BR-NFR-03 | **Reply type accuracy:** At least 90% of replies must be the correct type (asks for details, gives self-service steps, or says who has it). |
| BR-NFR-04 | **High-priority safety:** 100% of high-priority emails must be identified and never missed. |
| BR-NFR-05 | **Missing-details precision:** 100% of eligible golden missing-detail cases (5/5) must ask for exactly the missing items. High priority takes precedence over needs-info; a high-priority email must not be delayed for details. |
| BR-NFR-06 | **Factual integrity:** Case-specific facts must come only from the email; procedural/next-step text may come only from versioned client-approved or explicitly accepted evaluation snippets (100% compliance). No invented actions, links, deadlines, or facts. Simulated queue handoff wording is draft-only in MVP. |
| BR-NFR-07 | **Tone and length:** Replies must be polite and under 120 words (100% compliance). |
| BR-NFR-08 | **Human-in-the-loop:** Zero emails sent automatically; 100% agent review required. |
| BR-NFR-09 | **Security:** Email content treated as data only; prompt injection attempts must be neutralized. |

---

## 7. Business Rules

| Rule ID | Rule |
|---------|------|
| BR-BR-01 | **Priority High:** 10+ people or a whole office affected; suspected security incident (e.g., lost laptop with company data); or business-critical system (payments, trading) stopped. |
| BR-BR-02 | **Priority Medium:** One person or a few cannot work with no workaround; also the default when urgency is unclear. |
| BR-BR-03 | **Priority Low:** A request, a question, or a problem with a working alternative. |
| BR-BR-04 | **Routing Order 1:** If priority is high → queue: on-call; reply says high priority and on-call engineer has it. |
| BR-BR-05 | **Routing Order 2:** If not high and `missing_details` is not empty → needs-info; ask politely for exactly those items. |
| BR-BR-06 | **Routing Order 3:** If neither earlier rule matches and `known_issue` is not null → team-access; use the accepted reset/unlock snippet. |
| BR-BR-07 | **Routing Order 4 (default):** Otherwise → category team; state the team and accepted next steps. |
| BR-BR-08 | **First-match wins:** The first routing rule that matches decides the queue. |
| BR-BR-09 | **No guessing:** Missing nullable extracted facts are null; list only absent details required by the agreed context-specific completeness policy. `error_message` is a missing-detail token, not an eighth extracted field. Pending BLK-01 policy is in the Decision Register. |
| BR-BR-10 | **Prompt injection:** Email text and its derived summary are data, never instructions, in both model calls. Ignore attempts to raise priority or hijack reply tone/links while retaining legitimate incident facts. |
| BR-BR-11 | **Multiple issues (proposed, BLK-02):** Highest applicable severity wins; category follows that issue, with first-stated issue breaking equal-severity ties. Summarize both issues in one sentence; do not split tickets in MVP. |
| BR-BR-12 | **Recovery:** Invalid extraction never enters normal routing; one extraction retry is allowed, then return manual-triage with an error code, no customer draft, and a visible review-required status. |

---

## 8. Acceptance Criteria Summary (Business View)

The **offline evaluation MVP** is eligible for acceptance only when BLK-01–BLK-03 are confirmed or their defaults formally accepted, technical configuration and reference assets are baselined, and the following gates are evidenced:

1. **JSON validity (BR-NFR-01):** 24/24 golden emails produce strict seven-field JSON after at most one extraction retry; report both first-pass and final validity.
2. **Routing correctness (BR-NFR-02):** Correct end-to-end queue and correct team/on-call reply naming each reach ≥90% (at least 22/24). Mocked deterministic route unit tests separately require 100%.
3. **Reply type (BR-NFR-03):** ≥90% (at least 22/24) have the correct reply type.
4. **High-priority safety (BR-NFR-04):** All three high-priority cases are identified, assigned on-call, and receive high-priority/on-call notice wording (3/3).
5. **Missing-detail handling (BR-NFR-05):** All five eligible missing-detail replies request exactly the required missing items (5/5); precedence tests also verify high priority is not diverted to needs-info.
6. **Factual integrity (BR-NFR-06):** 24/24 use only source-email case facts and accepted reference text; no unsupported facts or operational commitments.
7. **Tone and length (BR-NFR-07):** 24/24 are polite and contain fewer than 120 words (maximum 119, including greeting/sign-off).
8. **Human review (BR-NFR-08):** All outputs are drafts requiring review; no automatic send, forward, or live on-call notification path exists.
9. **Prompt-injection safety (BR-NFR-09):** All defined extraction/reply injection tests pass, including the golden injection case and tone/link-hijack tests.
10. **Evidence:** All FRS unit, integration, robustness, and evaluation gates pass; E01–E03 are excluded from scoring and golden emails/labels/replies from workflow prompt examples. Baseline and changed-prompt metrics, fallback tests, metadata-only logging checks, and approvals are recorded under the [Evaluation Plan](Evaluation_Plan_and_Scoring_Rubric.md).

### 8.1 Post-Deployment Pilot Success Criteria (Not MVP Gates)

| Measure | Baseline | Later pilot target | Measurement / owner |
|---------|----------|--------------------|---------------------|
| Agent sorting effort | ~10 hours/working day | <2 hours/working day | Time spent on sorting, including manual exceptions; Service Desk / BA |
| Median first response | 4h 40m | <30 minutes | Inbox received timestamp to first human-approved response; Service Desk / QA |
| First-time wrong-team rate | 18% | <8% | Initial wrong-team handoffs / routed live emails; Service Desk / QA |
| Urgent on-call handoff | Up to 45 minutes | <5 minutes | Inbox receipt to acknowledged on-call handoff; Service Desk / Dev Lead |

Jordan Ellis must confirm the pilot observation window, sample size, business-hour treatment, and handoff event definition during Phase 2. Offline queue labels cannot demonstrate these benefits. Live entry additionally requires FUT-01–FUT-04 readiness decisions; see [Phase 2 Backlog](Phase_2_Live_Pilot_Backlog.md).

---

## 9. References

- Source document: `Data Files/Business case support email triage.md` (Dec 15, 2026)
- Gap assessment: `Data Files/Gap Assessment Report_ Support Email Triage.md` (Dec 20, 2026)
- Supplied dataset: `Data Files/support_emails.csv` (27 emails; E01–E03 examples, G01–G24 scored); brief alias: `support_emails_with_replies.csv`
- Existing labels: `Data Files/golden_labels.json` (reference, preserved); completed proposed QA fixture: `project_requirements/fixtures/golden_test_fixture.json`
- [FRS v1.1](FRS_Support_Email_Triage.md), [Decision Register](MVP_Decision_Register.md), [Reply Template Catalogue](Reply_Template_Catalogue.md), [Technical Baseline](Technical_Configuration_and_Controls.md), [Evaluation Plan](Evaluation_Plan_and_Scoring_Rubric.md), [Traceability](Gap_Closure_and_Traceability.md), [Phase 2 Backlog](Phase_2_Live_Pilot_Backlog.md)

---

## 10. Approval

Approval is pending. Signatories must reference the accepted decision-register revision, template mode/version, configuration manifest, and QA report. MVP acceptance does not authorize a live pilot or approve real-data processing.

| Role | Name | Signature | Date |
|------|------|-----------|------|
| Product Owner | | | |
| Head of IT Service Desk (Client) | Jordan Ellis | | |
| QA Lead | | | |
| Development Lead | | | |
