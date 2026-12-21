# Phase 2 / Live Pilot Discovery Backlog

| Field | Value |
|---|---|
| Version / date | 1.1 / December 20, 2026 |
| Owner | Product Owner; Jordan Ellis confirms business decisions |
| Status | Deferred discovery — not approved implementation scope |
| Boundary | FUT-01–FUT-04 do not block the fictional-data offline MVP; they do block applicable live-pilot entry |

## 1. Prioritization and Release Separation

The golden-set MVP accepts static text and returns drafts/recommendations only. Its sign-off does not authorize inbox access, real-data transmission to a model, sending mail or a production SLA. Conduct Phase 2 discovery separately, using the following backlog. “Deferred” means not required for offline evaluation, **not** safe to ignore before live use.

| ID | Discovery item | Phase 2 priority | Accountable owner / contributors | Dependency |
|---|---|---|---|---|
| FUT-01 | Live inbox and ITSM/ticketing integration | Live-entry critical | PO + Dev Lead / Service Desk, mailbox/ITSM admins | FUT-03 governance, FUT-04 operational controls |
| FUT-02 | Agent review/edit/override UX | Live-entry critical | PO + Service Desk / BA, UX, QA | FUT-01 delivery and handoff state model |
| FUT-03 | Privacy, hosting, access and retention | Live-entry critical before real-data processing | PO + Security/Privacy / Dev Lead, client governance | Data-flow and provider assessment |
| FUT-04 | Operational SLAs, cost, availability and language roadmap | Critical for agreed pilot controls; language expansion optional | PO + Service Desk / Dev Lead, Finance, QA | FUT-01 timing, FUT-02 staffing, FUT-03 hosting |

No dates, funded commitments or client approvals are assumed. PO assigns named owners and discovery dates during pilot planning.

## 2. FUT-01 — Live Inbox and Ticketing Integration

**Questions:** SMTP/IMAP, webhook or Graph API? Polling frequency? Mailbox permissions? Drafts in ITSM or mailbox? How are sender/thread IDs, attachments and duplicates handled? Which event confirms on-call has actually received the incident? How is handoff retried without duplicate tickets or messages?

**Discovery outputs:** Approved integration option and data-flow diagram; permission/credential plan; thread/idempotency/error contract; queue/ITSM mappings; monitoring and delivery evidence; attachment scope decision.

**Live-entry acceptance:** Demonstrate authorized ingestion, safe retry/deduplication, correct routing, visible failures, real handoff evidence and draft-only delivery without automated sending. Agree receipt-to-on-call timing events and validate under representative load. A label “on-call” is not an actual notification.

**Safe MVP deferral:** Static CSV/manual text has no connectivity dependency.

## 3. FUT-02 — Agent Review, Edit and Override UX

**Questions:** What interface shows source email, extraction, queue and draft? Who can approve, edit, reject, reroute or override priority? How are overrides audited? Can urgent incidents notify engineers while the customer draft waits for agent review? How are manual-triage cases surfaced and assigned? What happens when no reviewer is available?

**Discovery outputs:** Agent journeys and wireframes; role/access matrix; approval/override audit contract; manual-queue ownership; human workload and urgent handling process.

**Live-entry acceptance:** Agents can inspect facts, edit drafts, reroute and record override reasons; approval is explicit and auditable; no hidden send path; rejected drafts and technical failures remain visible. User testing verifies review workload and access controls.

**Safe MVP deferral:** Session draft output supports manual evaluation without building an agent application. The human-review business boundary is retained, not deferred.

## 4. FUT-03 — Data Privacy, Hosting and Retention

**Questions:** Which provider/tier/deployment is approved for financial-services email? Where is data processed? What real PII/customer/security information is permitted? What redaction is required before model calls? Are provider logging/training/retention settings acceptable? What are audit, content, prompt and backup retention/deletion windows? Who may view source emails and overrides?

**Discovery outputs:** Security/privacy assessment and approved hosting/data-flow; data classification; provider contractual/retention controls; access/encryption/secrets plan; numeric retention/deletion policy and incident-response process.

**Live-entry acceptance:** Obtain client Security/Privacy approval before real-data transmission; demonstrate required redaction, least-privilege access, sanitized logs, provider settings and tested retention/deletion procedures. Local cleanup is not evidence of provider deletion.

**Safe MVP deferral:** Only fictional/illustrative inputs are permitted. Metadata-only local logging and session cleanup still apply now; no production compliance claim is made.

## 5. FUT-04 — Operational SLAs, Cost and Availability

**Questions:** Per-email and high-priority latency targets? Daily LLM spend caps and cost alerting? Volume peaks beyond ~300/day? Availability/business-hour window? Manual fallback ownership during provider outages? Queue alert/recovery process? Language expansion and confidence/quality requirements?

**Discovery outputs:** Agreed SLO/SLA and cost model; monitoring dashboards/alerts; staffing/runbook and outage drills; capacity/load plan; separately prioritized language roadmap.

**Live-entry acceptance:** Validate representative latency/capacity, budget alerting, visible outage fallback and staffed urgent handoff. Agree pilot observation window and escalation policy. Multi-language features need distinct requirements/data/QA and are not silently added to English MVP.

**Safe MVP deferral:** The 24-English-case offline run has bounded attempts/timeouts but no high-availability or live cost/SLA obligation.

## 6. Pilot Success Measurement Plan — Proposed Definitions

| Measure | Target from source | Proposed measurement | Confirmation required |
|---|---|---|---|
| Agent sorting effort | <2 hours/working day from ~10 | Sum triage/sorting effort including review-related sorting and manual exceptions; separate reply editing effort to avoid scope ambiguity | Time-capture method, staffing, reporting days |
| Median first response | <30 minutes from 4h 40m | Receipt timestamp to first human-approved reply sent | Business hours, auto-acknowledgment exclusions, timestamps |
| Wrong-team rate | <8% from 18% | Initial incorrect team assignments / team-routed live emails, with adjudicated reroute reasons | Denominator, needs-info exclusions and genuine later issue changes |
| Urgent handoff | <5 minutes from up to 45m | Email receipt to acknowledged on-call delivery | What counts as acknowledgment, percentile vs every-event compliance, incident clock |

Jordan Ellis and QA must agree sample size, observation window, metric definitions and treatment of non-working hours before pilot launch. Offline accuracy cannot evidence these benefits. Source targets remain strict “under” thresholds, not ≤ thresholds.

## 7. Live-Pilot Entry Checklist — Separate Approval

- [ ] Offline MVP accepted with known limitations; placeholder templates replaced by final approved operational copy.
- [ ] FUT-01 integration and actual handoff verified; live delivery/duplicate/error monitoring in place.
- [ ] FUT-02 agent approval/override/manual-triage process tested and staffed.
- [ ] FUT-03 real-data hosting/privacy/access/retention approvals recorded.
- [ ] FUT-04 latency/cost/outage/capacity controls and runbook approved.
- [ ] Pilot metrics, observation window and stop/rollback criteria agreed.
- [ ] Client/PO/QA/Dev Lead and relevant Security/Privacy sign-offs obtained.

All boxes are pending. This backlog decouples Phase 2 discovery from offline MVP acceptance while preserving a firm barrier to unapproved live deployment.
