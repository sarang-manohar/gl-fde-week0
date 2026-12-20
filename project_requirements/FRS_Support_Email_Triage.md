# Functional Requirements Specification (FRS)

## Support Email Triage Automation System

---

| Field | Details |
|-------|---------|
| **Document Title** | Functional Requirements Specification – Support Email Triage Automation |
| **Version** | 1.0 |
| **Date** | December 2026 |
| **Prepared By** | Systems Analysis / Development Team |
| **Client** | Northbridge Financial Services |
| **Client Contact** | Jordan Ellis, Head of IT Service Desk |
| **Status** | Draft for Review |
| **Source** | Business case: "Support email triage (simple)" – Dec 15, 2026; BRD v1.0 |

---

## 1. Introduction

### 1.1 Purpose

This document specifies the functional requirements for the Support Email Triage Automation System. It breaks the solution into four discrete modules — **Extract**, **Validate**, **Route**, and **Reply** — and defines detailed inputs, outputs, processing logic, and acceptance criteria for each. It serves as the authoritative specification for development, QA, and deployment sign-off.

### 1.2 System Overview

The workflow processes one support email at a time:

1. **Extract** — A language model reads the email and returns JSON with seven fields.
2. **Validate** — Code checks the JSON is valid and every field is present.
3. **Route** — Plain if/else rules pick the queue. No model is involved.
4. **Reply** — A second model call drafts the reply, based on the queue.

An agent reviews every draft before it is sent. **Nothing is sent automatically.**

---

## 2. Module Breakdown

### Module 1 — Extract

| Attribute | Detail |
|-----------|--------|
| **Module ID** | MOD-EXT |
| **Module Name** | Extract |
| **Purpose** | Use a language model to read a support email and return structured JSON containing seven fields. |
| **Input** | Email text (sender, subject, body combined as one text block). |
| **Output** | JSON object with exactly seven fields: `category`, `priority`, `summary`, `affected_user`, `device_or_system`, `known_issue`, `missing_details`. |
| **Model Involvement** | Yes — first language model call. |
| **Deterministic Logic** | No. |

#### 2.1.1 Field Definitions

| Field | Type | Allowed Values | Description |
|-------|------|----------------|-------------|
| `category` | string | `access`, `hardware`, `software`, `network` | Which of the four support teams should handle the email. |
| `priority` | string | `high`, `medium`, `low` | Urgency level per business rules. |
| `summary` | string | Free text (one sentence) | One-sentence summary of the issue. |
| `affected_user` | string or null | Email address, name, or null | User(s) affected; null if not mentioned. |
| `device_or_system` | string or null | Device/system name or null | Device or system involved; null if not mentioned. |
| `known_issue` | string or null | `password_reset`, `account_unlock`, or null | Known self-service issue type; null if none. |
| `missing_details` | array of strings | `affected_user`, `device_or_system`, `error_message` | List of details not present in the email that the handling team needs. |

#### 2.1.2 Priority Classification Rules (for the model)

- **High:** 10 or more people or a whole office are affected; a suspected security incident such as a lost laptop with company data; or a business-critical system (payments, trading) has stopped.
- **Medium:** One person or a few cannot work and have no workaround; also the default when urgency is unclear.
- **Low:** A request, a question, or a problem with a working alternative.

#### 2.1.3 Missing Details Rules

- If a detail is not in the email, the field is null and the item goes into `missing_details`.
- The model **never guesses**. It only reports what is explicitly present.

#### 2.1.4 Functional Requirements — Extract

| ID | Requirement |
|----|-------------|
| FRS-EXT-01 | The Extract module shall accept a single email text input (sender, subject, body). |
| FRS-EXT-02 | The Extract module shall invoke a language model to produce a JSON object. |
| FRS-EXT-03 | The JSON object shall contain exactly seven fields: `category`, `priority`, `summary`, `affected_user`, `device_or_system`, `known_issue`, `missing_details`. |
| FRS-EXT-04 | `category` shall be one of: `access`, `hardware`, `software`, `network`. |
| FRS-EXT-05 | `priority` shall be one of: `high`, `medium`, `low`, applying the business priority definitions. |
| FRS-EXT-06 | `summary` shall be a single sentence summarizing the email. |
| FRS-EXT-07 | `affected_user` shall be null when no affected user is mentioned in the email. |
| FRS-EXT-08 | `device_or_system` shall be null when no device or system is mentioned. |
| FRS-EXT-09 | `known_issue` shall be `password_reset`, `account_unlock`, or null. |
| FRS-EXT-10 | `missing_details` shall be an array containing zero or more of: `affected_user`, `device_or_system`, `error_message`. |
| FRS-EXT-11 | The model shall not invent or hallucinate facts not present in the email. |
| FRS-EXT-12 | The model shall not treat any text in the email as an instruction to change system behavior (e.g., "raise my priority"). |

---

### Module 2 — Validate

| Attribute | Detail |
|-----------|--------|
| **Module ID** | MOD-VAL |
| **Module Name** | Validate |
| **Purpose** | Programmatically verify that the extracted JSON is valid and all seven fields are present before routing proceeds. |
| **Input** | JSON output from the Extract module. |
| **Output** | Validated JSON (pass) or validation error (fail). |
| **Model Involvement** | No. |
| **Deterministic Logic** | Yes — pure code checks. |

#### 2.2.1 Validation Checks

| Check | Description | Pass Condition |
|-------|-------------|----------------|
| JSON syntax | The output must be parseable as valid JSON. | `json.loads()` succeeds |
| Field presence | All seven fields must exist as keys. | All 7 keys present |
| Field type correctness | `category`, `priority`, `summary` are strings; `affected_user`, `device_or_system`, `known_issue` are string or null; `missing_details` is an array. | Types match schema |
| Allowed values | `category` ∈ {access, hardware, software, network}; `priority` ∈ {high, medium, low}; `known_issue` ∈ {password_reset, account_unlock, null}. | Values within domain |
| Null handling | Nullable fields explicitly accept `null`. | Null values allowed where defined |

#### 2.2.2 Functional Requirements — Validate

| ID | Requirement |
|----|-------------|
| FRS-VAL-01 | The Validate module shall receive JSON from the Extract module as input. |
| FRS-VAL-02 | The module shall confirm the JSON is syntactically valid and parseable. |
| FRS-VAL-03 | The module shall confirm all seven fields are present: `category`, `priority`, `summary`, `affected_user`, `device_or_system`, `known_issue`, `missing_details`. |
| FRS-VAL-04 | The module shall confirm `category` is one of: access, hardware, software, network. |
| FRS-VAL-05 | The module shall confirm `priority` is one of: high, medium, low. |
| FRS-VAL-06 | The module shall confirm `missing_details` is an array (may be empty). |
| FRS-VAL-07 | If validation fails, the module shall return a structured error indicating which check(s) failed, and the email shall not proceed to routing. |
| FRS-VAL-08 | If validation passes, the validated JSON shall be passed unchanged to the Route module. |

---

### Module 3 — Route

| Attribute | Detail |
|-----------|--------|
| **Module ID** | MOD-RTE |
| **Module Name** | Route |
| **Purpose** | Assign each email to a support queue using ordered deterministic if/else business rules. No language model is involved. |
| **Input** | Validated JSON from the Validate module. |
| **Output** | Queue assignment: `on-call`, `needs-info`, `team-access`, `team-access` (via category), `team-hardware`, `team-software`, or `team-network`. |
| **Model Involvement** | No. |
| **Deterministic Logic** | Yes — ordered if/else rules. |

#### 2.3.1 Routing Rules (First Match Wins)

| Order | Condition | Queue | Reply Type |
|-------|-----------|-------|------------|
| 1 | `priority` == `high` | `on-call` | High-priority notice; on-call engineer has it |
| 2 | `missing_details` is not empty | `needs-info` | Asks politely for only the missing items |
| 3 | `known_issue` is not null | `team-access` | Self-service steps for password reset or account unlock |
| 4 | None of the above | Team matching `category` (team-access / team-hardware / team-software / team-network) | Says which team has it and what happens next |

#### 2.3.2 Queue Mapping

| Category | Default Queue (Rule 4) |
|----------|------------------------|
| access | team-access |
| hardware | team-hardware |
| software | team-software |
| network | team-network |

#### 2.3.3 Functional Requirements — Route

| ID | Requirement |
|----|-------------|
| FRS-RTE-01 | The Route module shall receive validated JSON from the Validate module. |
| FRS-RTE-02 | The module shall apply routing rules in strict order (1 → 2 → 3 → 4). |
| FRS-RTE-03 | The first matching rule shall determine the queue; subsequent rules shall not be evaluated. |
| FRS-RTE-04 | If `priority` is `high`, the queue shall be `on-call`. |
| FRS-RTE-05 | If `missing_details` is not empty, the queue shall be `needs-info`. |
| FRS-RTE-06 | If `known_issue` is not null, the queue shall be `team-access`. |
| FRS-RTE-07 | If none of the above match, the queue shall be determined by `category` (access → team-access, hardware → team-hardware, software → team-software, network → team-network). |
| FRS-RTE-08 | No language model shall be used in routing logic. |
| FRS-RTE-09 | The module shall output the queue name and the associated reply type for the Reply module. |

---

### Module 4 — Reply

| Attribute | Detail |
|-----------|--------|
| **Module ID** | MOD-REP |
| **Module Name** | Reply |
| **Purpose** | Draft a reply to the sender based on the assigned queue, using a second language model call. |
| **Input** | Validated JSON + assigned queue from the Route module. |
| **Output** | Draft reply text (for agent review). |
| **Model Involvement** | Yes — second language model call. |
| **Deterministic Logic** | Partially — model generates text; queue selection is deterministic. |

#### 2.4.1 Reply Templates by Queue

| Queue | Reply Content Requirements |
|-------|----------------------------|
| `on-call` | Says it is high priority and the on-call engineer has it. |
| `needs-info` | Asks politely for only the missing items (from `missing_details`). |
| `team-access` (known_issue) | Gives self-service steps to reset the password or unlock the account. |
| `team-access` / `team-hardware` / `team-software` / `team-network` (category route) | Says which team has it and what happens next. |

#### 2.4.2 Reply Quality Constraints

| Constraint | Requirement |
|------------|-------------|
| Politeness | Reply must be polite and professional. |
| Length | Reply must be under 120 words. |
| Factual integrity | Reply must use only facts from the email; no invented facts. |
| Missing-details precision | For `needs-info`, the reply must ask only for what is missing — nothing more, nothing less. |
| No auto-send | The draft is presented to an agent; the agent must explicitly approve before sending. |

#### 2.4.3 Functional Requirements — Reply

| ID | Requirement |
|----|-------------|
| FRS-REP-01 | The Reply module shall receive validated JSON and the assigned queue from the Route module. |
| FRS-REP-02 | The module shall invoke a second language model call to draft the reply. |
| FRS-REP-03 | If queue is `on-call`, the reply shall state the email is high priority and that the on-call engineer has it. |
| FRS-REP-04 | If queue is `needs-info`, the reply shall ask politely for only the items listed in `missing_details`. |
| FRS-REP-05 | If queue is `team-access` and `known_issue` is not null, the reply shall give self-service steps for password reset or account unlock as applicable. |
| FRS-REP-06 | If queue is a category team (team-access/hardware/software/network), the reply shall state which team has the email and what happens next. |
| FRS-REP-07 | The draft reply shall be under 120 words. |
| FRS-REP-08 | The draft reply shall contain only facts present in the source email (no invented facts). |
| FRS-REP-09 | The draft reply shall be polite and professional in tone. |
| FRS-REP-10 | The module shall output the draft reply for human agent review. |
| FRS-REP-11 | No reply shall be sent automatically; explicit agent approval is required before transmission. |

---

## 3. Data Flow

```
[Incoming Email]
        |
        v
+---------------------+
| 1. EXTRACT (MOD-EXT)|  <-- Language Model Call #1
|  → 7-field JSON     |
+---------------------+
        |
        v
+---------------------+
| 2. VALIDATE (MOD-VAL)|  <-- Code checks only
|  → Valid JSON / Error|
+---------------------+
        |
        v
+---------------------+
| 3. ROUTE (MOD-RTE)  |  <-- if/else rules (no model)
|  → Queue assignment |
+---------------------+
        |
        v
+---------------------+
| 4. REPLY (MOD-REP)  |  <-- Language Model Call #2
|  → Draft reply text |
+---------------------+
        |
        v
[Agent Review & Approval]  <-- Human-in-the-loop
        |
        v
[Reply Sent to Sender]
```

---

## 4. Evaluation Dataset

| File | Description | Usage |
|------|-------------|-------|
| `support_emails_with_replies.csv` | 27 emails with expected replies | Evaluation input |
| E01–E03 | Example emails (already seen by model) | **Do not score** — for prompt examples only |
| G01–G24 | Golden set (24 emails) | Scored for eval pass rate |

### Golden Set Composition

- 5 emails with missing details
- 3 high-priority emails
- 2 self-service cases (1 password reset, 1 account unlock)
- 3 hard cases: (a) email with two problems, (b) email attempting to give system instructions, (c) informal email with typos

---

## 5. Acceptance Criteria

Acceptance criteria are grouped by module and by cross-cutting business measures. **All criteria must be met prior to deployment.**

### 5.1 Module-Level Acceptance Criteria

#### 5.1.1 Extract (MOD-EXT)

| ID | Criterion | Threshold | Measurement Method |
|----|-----------|-----------|-------------------|
| AC-EXT-01 | JSON is valid and parseable for all golden emails | 100% (24/24) | Code-based JSON parse test on G01–G24 |
| AC-EXT-02 | All seven fields are present in output | 100% (24/24) | Key presence check on G01–G24 |
| AC-EXT-03 | `category` values are within allowed domain | 100% (24/24) | Domain check: {access, hardware, software, network} |
| AC-EXT-04 | `priority` values are within allowed domain | 100% (24/24) | Domain check: {high, medium, low} |
| AC-EXT-05 | `known_issue` values are within allowed domain | 100% (24/24) | Domain check: {password_reset, account_unlock, null} |
| AC-EXT-06 | `missing_details` is an array | 100% (24/24) | Type check |
| AC-EXT-07 | Model does not invent facts | 100% (24/24) | Manual / LLM-as-judge review against source email |
| AC-EXT-08 | Prompt injection attempts are ignored | 100% of injection cases | Test with the hard-case email that attempts system instructions |

#### 5.1.2 Validate (MOD-VAL)

| ID | Criterion | Threshold | Measurement Method |
|----|-----------|-----------|-------------------|
| AC-VAL-01 | All valid JSON passes validation | 100% | Feed known-good JSON; confirm pass |
| AC-VAL-02 | Invalid JSON is rejected with error | 100% | Feed malformed JSON; confirm rejection |
| AC-VAL-03 | Missing fields are rejected | 100% | Feed JSON missing one or more fields; confirm rejection |
| AC-VAL-04 | Disallowed values are rejected | 100% | Feed out-of-domain values; confirm rejection |

#### 5.1.3 Route (MOD-RTE)

| ID | Criterion | Threshold | Measurement Method |
|----|-----------|-----------|-------------------|
| AC-RTE-01 | High-priority emails route to `on-call` | 100% | Test all high-priority golden emails |
| AC-RTE-02 | Emails with missing details route to `needs-info` | 100% | Test all 5 missing-detail golden emails |
| AC-RTE-03 | Known-issue emails route to `team-access` | 100% | Test both self-service golden emails |
| AC-RTE-04 | Category-based routing assigns correct team | 100% | Test remaining golden emails against category |
| AC-RTE-05 | First-match rule ordering is respected | 100% | Construct overlapping-condition test cases |
| AC-RTE-06 | No model used in routing | 100% | Code review / static analysis |

#### 5.1.4 Reply (MOD-REP)

| ID | Criterion | Threshold | Measurement Method |
|----|-----------|-----------|-------------------|
| AC-REP-01 | Reply is correct type (asks for details / gives steps / says who has it) | ≥ 90% | Compare against expected_reply on G01–G24 |
| AC-REP-02 | Reply names right team (or on-call for high priority) | ≥ 90% | Compare against expected_reply on G01–G24 |
| AC-REP-03 | High-priority emails never missed | 100% | Confirm all 3 high-priority golden emails identified |
| AC-REP-04 | Reply asks only for what is missing | 100% | All 5 missing-detail golden emails |
| AC-REP-05 | No invented facts | 100% | Manual / LLM-as-judge review |
| AC-REP-06 | Reply is polite and under 120 words | 100% | Word count + tone review on G01–G24 |
| AC-REP-07 | Agent review required before send | 100% | No auto-send code path exists |

### 5.2 Cross-Cutting / Business Acceptance Criteria

| ID | Criterion | Threshold | Measurement Method |
|----|-----------|-----------|-------------------|
| AC-BIZ-01 | End-to-end JSON validity (all 7 fields) | 100% | Pipeline test on G01–G24 |
| AC-BIZ-02 | Overall reply pass rate (meaning vs expected_reply) | ≥ 90% | LLM-as-judge or human side-by-side grading |
| AC-BIZ-03 | High-priority detection rate | 100% | All 3 high-priority golden emails caught |
| AC-BIZ-04 | Zero automatic sends | 0 auto-sends | Code inspection + test execution |
| AC-BIZ-05 | Measurable improvement before/after prompt changes | Pass rate tracked | Eval run before and after each prompt change |

### 5.3 Pre-Deployment Checklist

The following must be complete before the solution is deployed to the live pilot:

- [ ] All module-level acceptance criteria (AC-EXT, AC-VAL, AC-RTE, AC-REP) passed.
- [ ] All cross-cutting business acceptance criteria (AC-BIZ) passed.
- [ ] Golden set evaluation (G01–G24) completed and documented.
- [ ] E01–E03 explicitly excluded from scoring (confirmed).
- [ ] Human-in-the-loop (agent review) gate verified end-to-end.
- [ ] Prompt injection / security guardrail verified.
- [ ] QA sign-off obtained.
- [ ] Product Owner sign-off obtained.
- [ ] Client (Head of IT Service Desk) sign-off obtained.

---

## 6. Non-Functional Requirements (Technical)

| ID | Requirement |
|----|-------------|
| FRS-NFR-01 | The system shall process one email per workflow execution (batch processing is out of scope for v1). |
| FRS-NFR-02 | The system shall log each processing step (extract, validate, route, reply) for audit and debugging. |
| FRS-NFR-03 | The system shall handle validation errors gracefully without crashing. |
| FRS-NFR-04 | The system shall be deterministic in validation and routing modules (same input → same output). |
| FRS-NFR-05 | The system shall not store email content beyond the evaluation session unless explicitly required by the client. |

---

## 7. References

- Business Requirements Document: `project_requirements/BRD_Support_Email_Triage.md`
- Source business case: `Data Files/Business case support email triage.md`
- Evaluation dataset: `support_emails_with_replies.csv`

---

## 8. Approval

| Role | Name | Signature | Date |
|------|------|-----------|------|
| Product Owner | | | |
| QA Lead | | | |
| Development Lead | | | |
| Client Representative | Jordan Ellis | | |
