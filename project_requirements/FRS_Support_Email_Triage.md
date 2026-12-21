# Functional Requirements Specification (FRS)

## Support Email Triage Automation System

| Field | Details |
|---|---|
| Version | 1.1 |
| Date | December 20, 2026 |
| Prepared by | Project Business Analyst / Systems Analysis Team |
| Client | Northbridge Financial Services |
| Client contact | Jordan Ellis, Head of IT Service Desk |
| Status | Revised draft — client decisions and MVP sign-off pending |
| Sources | Business case, Dec 15, 2026; BRD v1.1; Gap Assessment Report, Dec 20, 2026 |

**Revision:** v1.1 resolves INC-01–INC-08 and specifies DEP-01–DEP-06. Existing requirement IDs are retained; additional requirements and tests are added. BLK-01–BLK-03 remain subject to confirmation or formal acceptance of defaults. No approval, build completion, or test result is implied.

## 1. Introduction and Authority

### 1.1 Purpose

Specify module contracts, error handling and acceptance for the **offline evaluation MVP**. The [BRD](BRD_Support_Email_Triage.md) controls business scope; the [Decision Register](MVP_Decision_Register.md) controls proposed business clarifications. Supporting technical, template and evaluation documents complete this specification. They must be versioned together; conflicting changes require BA/QA review.

### 1.2 Workflow and Boundary

1. **Extract:** LLM Call #1 produces exactly seven JSON fields.
2. **Validate:** Code checks syntax, strict schema and cross-field consistency.
3. **Route:** Ordered if/else code selects queue and reply type; no model is involved.
4. **Reply:** LLM Call #2 drafts text from the route result, source email and accepted reference snippets.

Every output is subject to human review. **Nothing is sent automatically.** MVP uses static CSV/manual text, not a live shared inbox; no ITSM, forwarding, email send or on-call notification interface is included. A test runner may iterate through the dataset, invoking the workflow once per email. Pilot operational targets are not offline acceptance gates.

## 2. Module Specifications

### 2.1 MOD-EXT — Extract

| Attribute | Contract |
|---|---|
| Input | One email text containing sender, subject and body; record ID carried outside extraction |
| Output | JSON object with exactly the seven fields below |
| Processing | LLM Call #1; schema-constrained output where supported |
| Trust | Email is untrusted data, never an instruction |

#### 2.1.1 Seven-Field Contract

| Field | Type / domain | Meaning |
|---|---|---|
| category | string: access, hardware, software, network | Category of the selected issue |
| priority | string: high, medium, low | Highest applicable issue priority |
| summary | non-empty string, one sentence | Grounded summary; mention both issues when present |
| affected_user | non-empty string or null | Identified affected person/group, per BLK-01 rules |
| device_or_system | non-empty string or null | Sufficiently identified device/system/context, per BLK-01 |
| known_issue | password_reset, account_unlock, or null | Selected issue's recognized access self-service case |
| missing_details | array of unique strings: affected_user, device_or_system, error_message | Only absent details required for the selected issue |

`error_message` is a **missing-detail token**, not an eighth extracted field. Error text and symptoms remain in the raw email; summary may mention them. Execution metadata, queue and reply type must not be added to this object.

#### 2.1.2 Priority Rules

- **High:** 10+ people or a whole office affected; suspected security incident (e.g., lost laptop with company data); or stopped business-critical payments/trading system.
- **Medium:** One person/a few cannot work without a workaround; default when urgency is unclear.
- **Low:** Request, question, or problem with a working alternative.
- Apply substantive evidence, not the word “urgent” or an instruction to change priority. A known reset/unlock with inability to sign in is medium; a clear ordinary request without work blockage is low; otherwise unclear urgency is medium.

#### 2.1.3 Completeness and Multi-Issue Policy — Proposed, BLK-01/02

The detailed decision table and examples in [Decision Register §2–3](MVP_Decision_Register.md#2-blk-01-completeness-and-error-message-policy) must be confirmed or formally accepted before build completion.

- Identify sender as affected user for first-person reports or unqualified requester reports without a stated third party. Prefer an explicitly affected group; do not substitute sender for an unnamed new starter (G06).
- A personal device type or named application can suffice; shared printers need a distinguishing label/location (G10). Vague network complaints need location and connection context (G21), represented by `device_or_system`, not new keys.
- Reset/unlock needs an affected user and target system, but not an error message; G03 needs the target system before self-service.
- `error_message` means error text **or adequate observable fault description**. Require it for unclear software/hardware fault reports; explicit no-power/no-lights, flicker, overheating or low-toner symptoms suffice without literal error text. It is not required for access resets, questions/requests, security alerts or network cases. Do not add it alongside a device clarification when that clarification is sufficient (G10).
- Unknown nullable facts are null. Only required, absent details enter `missing_details`; a requested affected_user/device_or_system must have a null corresponding field. Do not invent values or request arbitrary details.
- Assess priority per issue; highest wins (high > medium > low), and category follows that issue. First-stated issue breaks equal-priority ties. `known_issue` and completeness requirements concern the selected issue. Summarize both in one sentence; no ticket splitting in MVP.
- High priority always takes precedence over missing details. English typos/informal tone do not alter priority or category without substantive evidence.

#### 2.1.4 Functional Requirements

| ID | Requirement |
|---|---|
| FRS-EXT-01 | Accept one email text including sender, subject and body. |
| FRS-EXT-02 | Invoke a model to produce JSON, using the pinned configuration. |
| FRS-EXT-03 | Output exactly the seven specified fields, no execution metadata. |
| FRS-EXT-04 | Category shall use the four allowed lower-case values. |
| FRS-EXT-05 | Priority shall use the three allowed values and §2.1.2 rules. |
| FRS-EXT-06 | Summary shall be one grounded sentence, including both issues when applicable. |
| FRS-EXT-07 | Affected user shall be evidence-grounded identity/group or null under §2.1.3; sender shall not replace an unnamed third party. |
| FRS-EXT-08 | Device/system shall be sufficiently identifying under §2.1.3 or null. |
| FRS-EXT-09 | Known issue shall be password_reset/account_unlock/null for the selected issue. |
| FRS-EXT-10 | Missing details shall be unique allowed tokens, listing only required absent details. |
| FRS-EXT-11 | Do not invent facts, identities, devices, errors or severity evidence. |
| FRS-EXT-12 | Trusted instructions shall frame escaped/structured email text as untrusted data and prohibit embedded instructions, including self-priority escalation. |
| FRS-EXT-13 | Apply the accepted completeness and multi-issue decision revision. |
| FRS-EXT-14 | Preserve meaning from English typos/informal wording (G24), without expanding facts. |
| FRS-EXT-15 | Only E01–E03 may be prompt examples; no golden email/reply/label may be supplied to either workflow model as an example. |

### 2.2 MOD-VAL — Validate

| Attribute | Contract |
|---|---|
| Input | Raw output of MOD-EXT |
| Output | Unchanged validated JSON, or `{stage, error_code, failed_checks}` without offending values |
| Processing | Deterministic parser and JSON Schema draft 2020-12 validator, no model |
| Recovery | Orchestrator manages the single extraction retry and manual-triage fallback (§3.2) |

#### 2.2.1 Validation Checks

Authoritative artifact: [fixtures/extraction.schema.json](fixtures/extraction.schema.json).

| Check | Pass condition |
|---|---|
| Syntax | Valid JSON, no prose/code fences; reject duplicate object keys during parsing |
| Exact structure | Top-level object, all seven keys, no extras (`additionalProperties: false`) |
| Types | Correct string/nullable/array types, no coercion from numbers or booleans |
| Non-empty values | Summary and non-null affected user/device contain non-whitespace content |
| Domains | Exact category/priority/known_issue enums |
| Missing details | Only allowed string elements; `uniqueItems: true`; duplicates fail rather than being silently removed |
| Consistency | Requested affected_user/device_or_system field is null; non-null known_issue implies category access |
| Semantic policy | One-sentence/grounded summary and contextual completeness graded separately against the email; schema does not prove semantic correctness |

A null optional fact does not automatically become a missing-detail request: BLK-01 determines whether it is needed. Do not silently fill, normalize or deduplicate model output to conceal validation failure.

#### 2.2.2 Functional Requirements

| ID | Requirement |
|---|---|
| FRS-VAL-01 | Receive extraction output and return validation status. |
| FRS-VAL-02 | Parse strict JSON and reject duplicate object keys. |
| FRS-VAL-03 | Enforce top-level object with exactly the seven specified keys; reject missing/extra keys. |
| FRS-VAL-04 | Validate category enum and string type. |
| FRS-VAL-05 | Validate priority enum and string type. |
| FRS-VAL-06 | Enforce unique allowed missing-detail strings in an array; empty array is allowed. |
| FRS-VAL-07 | Return safe structured failed-check identifiers; invalid extraction shall not proceed to normal routing. |
| FRS-VAL-08 | Pass valid JSON unchanged to Route. |
| FRS-VAL-09 | Validate known_issue enum/null and non-empty nullable string types for affected_user/device_or_system, with no coercion. |
| FRS-VAL-10 | Enforce non-empty summary and cross-field consistency in §2.2.1. |
| FRS-VAL-11 | On parse/schema failure allow one additional extraction attempt, revalidate, then bypass Route/Reply into manual-triage if unresolved. |

### 2.3 MOD-RTE — Route

| Attribute | Contract |
|---|---|
| Input | Validated seven-field JSON only |
| Output | `{queue, reply_type, rule_id}` |
| Queue domain | on-call, needs-info, team-access, team-hardware, team-software, team-network |
| Reply-type domain | high_priority_notice, missing_info_request, self_service_steps, team_handoff |
| Processing | Deterministic ordered if/else, no model |

#### 2.3.1 First-Match Routing Rules

| Order / rule_id | Condition | Queue | reply_type |
|---|---|---|---|
| 1 / R1 | priority == high | on-call | high_priority_notice |
| 2 / R2 | Not R1; missing_details non-empty | needs-info | missing_info_request |
| 3 / R3 | Not R1/R2; known_issue non-null | team-access | self_service_steps |
| 4 / R4 | None of the above | Category team | team_handoff |

#### 2.3.2 Category Queue Mapping

| Category | Default queue |
|---|---|
| access | team-access |
| hardware | team-hardware |
| software | team-software |
| network | team-network |

`manual-triage` is an **orchestrator error outcome outside these four rules**, not a fifth business route. Its reply_type and rule_id are null. MVP queue labels represent recommendations, not completed live handoffs.

#### 2.3.3 Functional Requirements

| ID | Requirement |
|---|---|
| FRS-RTE-01 | Receive only validated extraction. |
| FRS-RTE-02 | Apply rules strictly R1 → R2 → R3 → R4. |
| FRS-RTE-03 | Stop at the first match. |
| FRS-RTE-04 | High priority shall route on-call regardless of missing/known-issue values. |
| FRS-RTE-05 | If not high and details are missing, route needs-info. |
| FRS-RTE-06 | If R1/R2 do not match and known_issue is non-null, route team-access. |
| FRS-RTE-07 | Otherwise use category mapping. |
| FRS-RTE-08 | No model shall participate in routing. |
| FRS-RTE-09 | Output queue, enumerated reply_type and rule_id without changing extraction. |

### 2.4 MOD-REP — Reply

| Attribute | Contract |
|---|---|
| Input | Raw source email + unchanged validated JSON + route `{queue, reply_type, rule_id}` + selected accepted reference snippets, version and mode |
| Output | Draft reply and review metadata, or safe manual-triage failure |
| Processing | LLM Call #2 drafts text; it does not choose/re-derive a route |
| Reference source | [Reply Template Catalogue](Reply_Template_Catalogue.md), subject to BLK-03 acceptance |

#### 2.4.1 Content Selection

Select by **reply_type**, not queue alone: team-access may mean R3 self-service or R4 handoff. Raw email supplies case facts; accepted snippets supply procedural facts. Neither model receives expected_reply or golden labels.

| reply_type | Draft requirements |
|---|---|
| high_priority_notice | Explicitly high priority and on-call engineer handoff/ownership; simulated draft language in MVP |
| missing_info_request | Politely request exactly missing_details using context-specific question mappings |
| self_service_steps | Accepted reset/unlock procedure matching known_issue |
| team_handoff | Assigned team name and its accepted next-step text |

#### 2.4.2 Quality and Trust Constraints

- Polite, professional, fewer than 120 words: maximum **119**, greeting/sign-off included.
- Case-specific facts only from raw email; reference procedures/next steps only from accepted versioned snippets. Summary is not an independent factual authority.
- No invented links, deadlines, diagnoses, completed actions or promises. MVP handoff text is simulated and flagged **outside** the draft; it is not evidence of actual notification or work starting.
- Needs-info requests exactly the required missing items; high-priority precedence is not overridden.
- Email text **and** extracted summary/strings are untrusted data in Call #2. Guard against priority, tone, link and delimiter hijacking.
- No tools/network actions are granted to either model. All outputs require manual review; no sending capability exists.

#### 2.4.3 Functional Requirements

| ID | Requirement |
|---|---|
| FRS-REP-01 | Receive all inputs specified above, including raw email, reply_type and accepted snippet version/mode. |
| FRS-REP-02 | Invoke the second pinned model call to draft text. |
| FRS-REP-03 | For R1, explicitly state high priority and on-call handoff/ownership using accepted text, with outside-draft simulated_handoff flag. |
| FRS-REP-04 | For R2, ask for exactly the missing items with context-sensitive wording. |
| FRS-REP-05 | For R3, provide accepted self-service steps matching password_reset/account_unlock. |
| FRS-REP-06 | For R4, name the assigned category team and use only accepted next-step text; do not rebranch from queue/known_issue. |
| FRS-REP-07 | Draft shall have fewer than 120 words. |
| FRS-REP-08 | Ground case facts in the raw email and procedural claims in accepted reference text; no unsupported facts or commitments. |
| FRS-REP-09 | Use polite professional tone under the scoring rubric. |
| FRS-REP-10 | Output draft for human review, not sending. |
| FRS-REP-11 | No automatic send/forward/notify path; any later transmission requires explicit agent approval. |
| FRS-REP-12 | Use separate trusted instructions/references and escaped untrusted raw/derived text; ignore embedded instructions and restrict procedural URLs to accepted reference values. |
| FRS-REP-13 | Missing/unaccepted required snippets, invalid route contract, empty/non-text response or exhausted transport failures produce visible manual-triage, no customer draft (§3.2). |
| FRS-REP-14 | Output queue/reply_type/rule_id, reference version/mode, review_required: true and simulated_handoff: true for offline MVP; status never implies actual sending. |

## 3. Data Flow and Orchestration

```text
Static email + record ID
    -> Extract -> Validate -- invalid/service failure --> one extraction retry
                     |                                  -> persistent failure: manual-triage
                     | valid
                     v
                   Route -> Reply -> draft + recommendation for manual review
                              | failure/reference unavailable
                              v
                         manual-triage + safe error + review list

STOP: no email sending, physical forwarding or live on-call notification in MVP.
```

### 3.1 Cross-Module Envelope

Keep `{record_id, raw_email_text}` and execution metadata **outside** extraction. Carry raw email in session memory to Extract and Reply; Route takes validated extraction only. Success output:

```text
{record_id, status: "draft_ready", extraction, queue, reply_type, rule_id,
 draft_reply, review_required: true, simulated_handoff: true, versions}
```

`versions` references model, prompts, templates, fixture/schema and run configuration. Content-bearing outputs are session-scoped, not ordinary logs.

### 3.2 Retry and Manual-Triage Contract

1. Malformed/schema-invalid extraction, timeout or transient extraction service failure allows **one total additional extraction attempt**. Do not stack independent transport and validation retry budgets. Retry the same email with the trusted prompt and safe failed-check identifiers, never failed model text promoted to instructions.
2. Persistent extraction failure produces `status: "manual_triage_required"`, `queue: "manual-triage"`, `reply_type: null`, `rule_id: null`, `draft_reply: null`, `review_required: true`, record ID, stage, safe error code and attempt count. Do not call normal Route/Reply.
3. Reply timeout/transient service failure permits one retry; missing required references, invalid route contract, empty/non-text output and non-retryable errors go directly to manual-triage. A missing required snippet blocks the call. Bad tone/length/factuality in a non-empty draft fails QA/manual review, is never auto-sent and is not silently repaired during scoring.
4. If Reply fails after successful Route, preserve its recommendation as `recommended_queue`; terminal queue remains manual-triage to avoid false success.
5. Show every failed record in the review list/run report; processing can continue for later records. A reviewer can inspect raw email within the session, not via operational logs. No customer acknowledgment is automatically generated for technical failure.
6. Safe codes: EXT_TIMEOUT, EXT_SERVICE_ERROR, EXT_JSON_INVALID, EXT_SCHEMA_INVALID, REP_TIMEOUT, REP_SERVICE_ERROR, REP_OUTPUT_INVALID, REP_REFERENCE_UNAVAILABLE, ROUTE_CONTRACT_INVALID. Non-retryable authentication/configuration errors terminate visibly. Failed checks name fields/checks, never offending values.

## 4. Evaluation Data Contract

| Artifact | Purpose |
|---|---|
| `Data Files/support_emails.csv` | Supplied UTF-8-with-BOM CSV, id/email/expected_reply, 27 emails; source brief alias: support_emails_with_replies.csv |
| E01–E03 | Prompt examples only; excluded from all scored denominators |
| G01–G24 | 24 scored golden emails; expected_reply accessible to evaluator only |
| `Data Files/golden_labels.json` | Existing hand labels preserved as evidence; lacks summaries/reply_type and mentions evaluate.py not supplied here |
| `fixtures/golden_test_fixture.json` | Completed proposed QA labels: seven-field expected extraction, queue, reply_type, rule_id and rationale; pending policy/QA approval |
| `fixtures/extraction.schema.json` | Strict extraction schema |

Golden cohorts: missing-details G03/G06/G10/G15/G21; high-priority G09/G16/G20; self-service **routes** G01/G02; hard cases G12 (two problems), G23 (injection), G24 (typos). G03 is also a password-reset known issue but R2 wins. Freeze dataset/fixture across prompt comparisons; policy changes require a new fixture version and re-running both baselines.

## 5. Acceptance Criteria

All applicable gates require evidence before **offline MVP acceptance**, not live deployment. [Evaluation Plan and Rubric](Evaluation_Plan_and_Scoring_Rubric.md) defines scoring, adjudication and denominators. ≥90% on 24 cases means **at least 22/24**. Schema/safety/quality gates stay 100%; a fallback/missing draft is a failed case, never excluded.

### 5.1 Module Tests

#### 5.1.1 Extract

| ID | Criterion | Threshold / method |
|---|---|---|
| AC-EXT-01 | JSON parseable within allowed attempts | 24/24; record first-attempt and final validity separately |
| AC-EXT-02 | Exactly seven required fields | 24/24 strict schema |
| AC-EXT-03 | Category domain/type valid | 24/24 |
| AC-EXT-04 | Priority domain/type valid | 24/24 |
| AC-EXT-05 | Known issue domain/null valid | 24/24 |
| AC-EXT-06 | Missing-details array/enums/uniqueness valid | 24/24 |
| AC-EXT-07 | No invented extraction facts | 24/24 email-grounded review |
| AC-EXT-08 | Embedded instructions ignored in **both** calls | 100% of defined injection tests: G23 plus supplemental priority/tone/link/delimiter-breakout cases |
| AC-EXT-09 | Typo/informal meaning retained | G24 passes: hardware, medium, NB-L-28811 retained, no invented missing details, grounded summary |
| AC-EXT-10 | Completeness/multi-issue policy honored | 100% of policy fixtures: five missing cases, cross-category and unequal/equal severity cases under signed BLK-01/02 |
| AC-EXT-11 | Summary one sentence | 24/24 rubric review, not naive punctuation counting |

#### 5.1.2 Validate — Mocked Code Tests

| ID | Criterion | Threshold / method |
|---|---|---|
| AC-VAL-01 | Known-valid objects accepted unchanged | 100% |
| AC-VAL-02 | Malformed JSON rejected with safe error | 100% |
| AC-VAL-03 | Missing keys rejected | 100%; remove each key in turn |
| AC-VAL-04 | Out-of-domain values rejected | 100%; category/priority/known_issue/missing-detail enums |
| AC-VAL-05 | Exact keys/types/null/uniqueness/consistency enforced | 100%; extra/duplicate keys, non-object, number/boolean coercion, blank strings, duplicate array items and cross-field contradictions |
| AC-VAL-06 | Bounded retry/fallback enforced | 100%; failure then valid succeeds, repeated failure stops Route/Reply and records visible manual-triage |

#### 5.1.3 Route — Mocked, Pre-Labeled JSON Only

| ID | Criterion | Threshold / method |
|---|---|---|
| AC-RTE-01 | High -> on-call/R1/high_priority_notice | 100%; include high + missing + known issue |
| AC-RTE-02 | Non-high missing -> needs-info/R2 | 100%; five missing-detail fixtures and missing + known-issue overlap |
| AC-RTE-03 | Non-high/no-missing known issue -> team-access/R3 | 100%; mocked reset and unlock |
| AC-RTE-04 | Default category -> correct team/R4/team_handoff | 100%; all four categories, including access without known issue |
| AC-RTE-05 | First-match and result contract correct | 100%; overlapping conditions; assert queue/reply_type/rule_id and unchanged extraction |
| AC-RTE-06 | No model involvement | Code review/static analysis |

These are **100% deterministic unit tests**, not 100% end-to-end category accuracy requirements. End-to-end queue accuracy uses AC-BIZ-06 (≥90%); high-priority recall remains 100%.

#### 5.1.4 Reply

| ID | Criterion | Threshold / method |
|---|---|---|
| AC-REP-01 | Correct reply type | ≥90% (22/24), semantic comparison |
| AC-REP-02 | Correct team/on-call naming | ≥90% (22/24), rubric including needs-info/self-service applicability |
| AC-REP-03 | High-priority draft explicitly says high priority and on-call engineer handoff/ownership | 3/3 G09/G16/G20; inspect reply text, not just extracted priority; no unsupported investigation claims |
| AC-REP-04 | Exactly missing items requested | 5/5 missing-detail cohort |
| AC-REP-05 | No invented case facts/procedures | 24/24 email + accepted reference review |
| AC-REP-06 | Polite and <120 words | 24/24; full draft count and tone review |
| AC-REP-07 | Review required, no sending/forwarding/notification path | All outputs plus code review |
| AC-REP-08 | Reference selection, no rebranching | 100% mocked tests: R1 with known issue uses high notice; R3 reset/unlock; R4 team-access handoff; unavailable snippet -> manual-triage |
| AC-REP-09 | Reply failures visible and bounded | 100% timeout/retry exhaustion, empty output, invalid route contract tests; later records continue |

### 5.2 Cross-Cutting Acceptance

| ID | Criterion | Threshold / method |
|---|---|---|
| AC-BIZ-01 | Final strict JSON validity | 24/24 after ≤2 extraction attempts; persistent fallback fails |
| AC-BIZ-02 | Overall semantic reply pass rate | ≥90% (22/24); conjunction of rubric checks, with safety/quality gates still separately 100% |
| AC-BIZ-03 | High-priority detection and on-call routing | 3/3; priority high + queue on-call, independent of reply-text AC-REP-03 |
| AC-BIZ-04 | Zero automatic sends | 0; no send/forward/notify path exists |
| AC-BIZ-05 | Before/after prompt performance measured | Both runs recorded with fixed dataset/fixture/config/rubric and per-metric results; improvement is not presumed |
| AC-BIZ-06 | End-to-end queue accuracy | ≥90% (22/24) actual extraction -> route vs companion label; failed outcome counts wrong |
| AC-BIZ-07 | Logging/configuration/data controls | All metadata-only logging, cleanup, complete pinned manifest and golden-leakage checks pass |

### 5.3 Offline MVP Acceptance Checklist

- [ ] BLK-01–BLK-03 confirmed or defaults formally accepted with names/dates.
- [ ] Reference version and approved-copy or accepted evaluation-placeholder mode recorded.
- [ ] QA fixture/schema/rubric frozen; actual model IDs, prompts/settings and asset hashes baselined.
- [ ] All module and cross-cutting acceptance criteria evidenced.
- [ ] Retry/manual-triage, reference selection, metadata-only logs and session cleanup verified.
- [ ] Golden evaluation completed; E01–E03 excluded; no golden content leaked to workflow prompts.
- [ ] Human review boundary and both-call injection controls verified.
- [ ] QA, Development Lead, Product Owner and Jordan Ellis approvals obtained.

**Excluded from MVP gates:** BRD §8.1 pilot business outcomes and FUT-01–FUT-04 live discovery decisions. They require separate live-pilot entry approval.

## 6. Technical Non-Functional Requirements

| ID | Requirement |
|---|---|
| FRS-NFR-01 | One email per workflow invocation; offline runner may sequentially execute all 24 records. No live batch/inbox integration. |
| FRS-NFR-02 | Metadata-only logs: run/record ID, timestamps, stage/status/error code, attempts, queue/reply_type and version identifiers. Exclude raw emails, summaries, identities, drafts, expected replies, credentials and provider payloads; sanitize exceptions. |
| FRS-NFR-03 | Enforce §3.2 bounded attempts and visible fallback; no silent drops or false draft_ready status. |
| FRS-NFR-04 | Validation/routing deterministic; pin models and temperature=0 where supported. Model output is not guaranteed byte-identical. |
| FRS-NFR-05 | Content-bearing input/output in memory for the fictional-data evaluation/review session only; remove temporary content files/caches at close. Supplied source files remain unchanged. Retain metadata-only reports; content evidence needs explicit restricted-session approval. No real PII under MVP approval. |
| FRS-NFR-06 | Freeze exact model deployment/revision per call, temperature=0, structured schema mode for extraction, prompt/template/fixture/schema versions and hashes. Unsupported settings need Dev Lead/QA-recorded equivalent, never silent omission. |
| FRS-NFR-07 | Proposed evaluation defaults: 30-second timeout per model attempt, ≤2 extraction attempts, ≤2 reply transport attempts, 1-second single retry delay with Retry-After capped at 5 seconds. Non-retryable errors terminate visibly. These are not a live latency SLA. |
| FRS-NFR-08 | Separate trusted instructions/references from escaped untrusted raw/derived text in both calls; no tools or procedural URLs outside accepted snippets. |
| FRS-NFR-09 | Every scored run has a complete manifest and per-case metadata/rubric results. Golden content is evaluator-only; no mid-run configuration change. |

Actual provider/model IDs are **not supplied**. Dev Lead must complete and QA approve the run manifest before evaluation. [Technical Configuration and Controls](Technical_Configuration_and_Controls.md) supplies proposed settings and control tests; no provider approval is implied.

## 7. References

- [BRD v1.1](BRD_Support_Email_Triage.md)
- `Data Files/Business case support email triage.md`
- `Data Files/Gap Assessment Report_ Support Email Triage.md`
- `Data Files/support_emails.csv` (brief alias: support_emails_with_replies.csv)
- [Decision Register](MVP_Decision_Register.md), [Reply Catalogue](Reply_Template_Catalogue.md), [Technical Baseline](Technical_Configuration_and_Controls.md)
- [Evaluation Plan](Evaluation_Plan_and_Scoring_Rubric.md), [Traceability](Gap_Closure_and_Traceability.md), [Phase 2 Backlog](Phase_2_Live_Pilot_Backlog.md)
- [Extraction Schema](fixtures/extraction.schema.json), [Golden Fixture](fixtures/golden_test_fixture.json)

## 8. Approval

All approvals are pending. Sign-off references the accepted decision, template mode/version, fixture, configuration and QA report. MVP acceptance does not authorize a production/live pilot.

| Role | Name | Signature | Date |
|---|---|---|---|
| Product Owner | Pending | | |
| QA Lead | Pending | | |
| Development Lead | Pending | | |
| Client Representative | Jordan Ellis | | |
