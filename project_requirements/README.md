# Support Email Triage — Requirements Pack v1.1

**Prepared:** December 20, 2026 · **Status:** Revised draft; stakeholder approval and product testing pending.

This pack revises the BRD/FRS against the senior BA gap assessment and adds the missing decision, reference, technical and QA documentation. It is an **offline fictional-data MVP specification**, not a live deployment approval.

## Documents

| Document | Purpose |
|---|---|
| [BRD](BRD_Support_Email_Triage.md) | Business scope, objectives, rules, offline acceptance and separate pilot targets |
| [FRS](FRS_Support_Email_Triage.md) | Seven-field/module contracts, strict validation, routing, drafting, fallback and test gates |
| [Gap Closure and Traceability](Gap_Closure_and_Traceability.md) | Response to all 8 inconsistencies, 6 dependencies, 3 blockers and 4 deferrals; BRD→FRS→test mapping |
| [MVP Decision Register](MVP_Decision_Register.md) | Proposed completeness/tie-break/reference decisions, assumptions and 30-minute client sign-off agenda |
| [Reply Template Catalogue](Reply_Template_Catalogue.md) | Proposed trusted reset/unlock/high/needs-info/team text and approval/placeholder controls |
| [Technical Configuration and Controls](Technical_Configuration_and_Controls.md) | Pinned-model/settings baseline, retry/error contract, both-call guardrails, metadata-only logs and run manifest |
| [Evaluation Plan and Scoring Rubric](Evaluation_Plan_and_Scoring_Rubric.md) | Code vs end-to-end tests, objective grading, exact denominators, hard cases and report template |
| [Phase 2 Live Pilot Backlog](Phase_2_Live_Pilot_Backlog.md) | FUT-01–FUT-04 discovery, live-entry readiness and later business metrics |
| [Extraction schema](fixtures/extraction.schema.json) | Draft 2020-12 machine-readable strict seven-field validation contract |
| [Golden test fixture](fixtures/golden_test_fixture.json) | Proposed expected seven-field JSON, queue/reply_type/rule_id for G01–G24 |

## Source Artifacts (Preserved)

- `Data Files/Business case support email triage.md`
- `Data Files/Gap Assessment Report_ Support Email Triage.md`
- `Data Files/support_emails.csv` — actual supplied filename; brief alias: support_emails_with_replies.csv
- `Data Files/golden_labels.json` — existing partial hand labels; completed proposed QA fixture is separate

Paths in the source list are relative to the project root, not this directory.

## Outstanding Decisions and Next Steps

1. Jordan Ellis must confirm or formally accept defaults for BLK-01 (required missing details), BLK-02 (multi-issue selection) and BLK-03 (procedures/next-step text and evaluation mode).
2. BA/QA freeze approved policies, catalogue, fixture and rubric; Dev Lead/QA select and record actual pinned model IDs and complete the configuration manifest.
3. Implement and execute the prescribed tests and baseline/change evaluations; no product pass rate is asserted by this pack.
4. Obtain QA/Dev Lead/PO/client offline acceptance. Plan live deployment separately under the Phase 2 backlog.

**Important:** No replies are automatically sent. Proposed snippets and placeholder URLs are not approved live procedures. Offline scores cannot demonstrate the later <2h sorting, <30m response, <8% wrong-team or <5m urgent handoff targets.
