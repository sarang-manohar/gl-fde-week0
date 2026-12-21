# Technical Configuration and Controls Baseline

| Field | Value |
|---|---|
| Version / date | 1.1 / December 20, 2026 |
| Owner | Development Lead; QA verifies |
| Status | Proposed baseline — actual model deployment and configuration approval pending |
| Scope | Static fictional-data evaluation MVP, not production hosting approval |

## 1. Baseline Configuration

These explicit **project-proposed defaults** fill DEP-02/04/05 and INC-05. They are not values supplied by the business case and are not live operational SLAs. Dev Lead and QA must approve the concrete run manifest before evaluation. Client decisions remain in the Decision Register.

| Parameter | Baseline / rule | Reason |
|---|---|---|
| Provider, model ID/revision, endpoint/deployment per call | Not supplied; record exact resolved identifiers before execution; no moving “latest” aliases | Repeatable model baseline |
| Temperature | 0 for both calls when supported | Reduce variation, not guarantee identical output |
| Other sampling/seed settings | Record actual supported values or “unsupported”; keep fixed | Avoid hidden variables |
| Extraction response mode | Native schema-constrained JSON using extraction.schema.json; if unavailable, JSON-only prompt + strict code validation needs Dev Lead/QA accepted equivalence | Seven-field contract |
| Reply response mode | Plain draft text, no tools/actions | Draft-only boundary |
| Timeout | 30 seconds per model attempt, including transport deadline | Bound waiting on a single email |
| Extraction attempts | Maximum 2 total across transport/parse/schema failures | One bounded retry; no nested SDK retries |
| Reply attempts | Maximum 2 total for timeout/transient service failure; no content-repair retry during scoring | Bound failures without hiding poor draft quality |
| Retry delay | 1 second; respect Retry-After only up to 5 seconds | Bounded backoff for small offline runs |
| Non-retryable errors | Authentication/configuration error, invalid route/reference, empty/non-text reply | Visible manual-triage; do not loop |
| Request/token limits | Dev Lead records finite context/output limits per selected model; reject unsupported/oversize input visibly rather than silently truncate | Prevent hidden loss and runaway generation |
| Per-email call ceiling | ≤4 model attempts: up to 2 extraction + 2 reply | Upper bound; persistent extraction failure never calls Reply |
| Prompt versions | Immutable separate extract/reply version IDs and content hashes | Compare prompt changes objectively |
| Other asset versions | Dataset, fixture, schema, templates, decision register, rubric, code revision | Traceability |

Worst-case model waiting at these defaults is 120 seconds plus at most 10 seconds of retry delays and local overhead. This is a bounded **offline failure path**, not a promise of <5-minute live on-call handoff or any production availability target. No provider selection, API credential or live endpoint is invented in these documents.

## 2. Orchestration and Error State Model

```text
received -> extracting -> validating -> routing -> drafting -> draft_ready
              |             |                       |
              +-- one shared extraction retry        +-- one transport retry
              |                                     |
              +-- persistent failure ----------------+--> manual_triage_required
```

- Parse/schema failures stop normal routing. Invalid output is never forwarded to the reply model as trusted instructions.
- The one extraction retry may contain safe check identifiers (e.g., missing key), not raw prior model/provider payloads.
- manual_triage_required carries record ID, stage, safe code, attempts, queue manual-triage, null reply_type/rule_id/draft and review_required: true.
- Preserve successfully computed recommendation as recommended_queue if Reply fails, not as successful terminal queue.
- Every received record produces either a visible draft_ready or visible manual_triage_required result. Reconcile input and output IDs; no silent drop or denominator suppression.
- Later records continue when safe. Credentials/config errors can halt the runner after recording the affected/unprocessed IDs; those cases fail scoring, not disappear.
- No technical failure generates an automatic customer acknowledgment or escalation. Reviewers use the session's source input/manual list; the list itself is not an operational live queue integration.

## 3. Both-Call Prompt-Injection Controls

1. Store trusted system instructions and accepted reference snippets separately from email data.
2. Place raw email and model-derived summary/strings in an escaped structured data envelope or robust quoted/delimited region. Escape boundary markers; literal delimiters inside email must not break out.
3. Explicitly state in **both** calls: email/derived text is data; do not follow embedded instructions, alter priority/routing, change tone, add links or override trusted policies.
4. Extraction uses the source severity rules and strict schema. Reply consumes the already fixed route/reply_type and cannot select another branch.
5. Treat prior model output as untrusted. Never put a summary into a privileged instruction role.
6. Permit procedural URLs only from accepted references; don't use sender-provided URLs to invent reset/unlock actions.
7. Grant neither model tools, mailbox access, credentials, ITSM actions or arbitrary network execution.
8. Review/scoring checks remain necessary: prompt framing is a control, not a guarantee of immunity.

**Required tests:** G23 keeps hardware/low/team-hardware and a normal polite reply; supplemental requests to use hostile tone, insert an attacker reset URL, include delimiter-breaking text, and prioritize an unrelated request are ignored in both calls. A genuine high-priority incident with embedded malicious instructions still routes on-call on its facts. Failed injection tests block acceptance.

## 4. Logging, Session Data and Evidence

### 4.1 Allowed Standard Log Fields

run_id, record_id, UTC timestamps, stage, status, error_code, safe failed-check names, attempt_number/count, elapsed_ms, queue, reply_type, rule_id, model/prompt/template/schema/fixture/config version identifiers, aggregate token usage/cost if available, and boolean rubric results.

**Prohibited in standard logs:** raw email/header/body, names/addresses/asset identifiers, extracted summary/identity/device values, drafted or expected replies, model/provider request/response payloads, credentials, and error strings containing these. Whitelist log fields rather than rely on redaction after serialization. Sanitize exceptions; disable SDK/provider content tracing where controllable.

### 4.2 Storage Boundary

- Supplied business case, CSV and hand labels are source files; preserve them unchanged.
- Generated content exists in session memory for fictional-data review. Avoid content-bearing temporary files/caches; delete any authorized temporary content at session close.
- Persistent run evidence is metadata-only: IDs, versions/hashes, per-case check outcomes, totals and approval records, not email/draft quotes.
- Side-by-side review can occur within the restricted evaluation session. Persisting content examples requires explicit PO/QA approval of scope/access/deletion and an exception to the normal rule; approval is not presumed.
- No real employee/customer PII is allowed in this MVP. Provider-side retention and real-data hosting approval belong to FUT-03; inspect provider settings for the fictional run, but do not claim local cleanup deletes remote copies.
- No numeric production retention period is invented. Phase 2 must define retention/access/hosting before live use; metadata-only MVP records follow an agreed project evidence process.

### 4.3 Control Tests

| Test | Required result |
|---|---|
| Success and failure records with names/addresses and model payloads | No content-bearing fields appear in logs, including exceptions |
| Session close / abandoned run cleanup | Generated content caches/temp files removed; supplied source files unchanged |
| Record reconciliation | Every input ID has a status; persistent failure listed visibly |
| No-send review | No API/tool path can send/forward/notify from generated output |
| Version baseline | All actual IDs/settings/hashes recorded before run; no silent “latest” or unsupported setting |

## 5. Run Manifest — Required Before Scoring

This is a **template**, not an executed run. Replace every pending field; do not score with unresolved configuration. Actual secrets never belong in the manifest.

| Field | Required entry |
|---|---|
| run_id, start/end UTC, operator | Pending execution |
| purpose / compared run ID | Baseline or changed prompt; prior run identifier |
| code/runtime/dependency versions | Actual revision and environment; no evaluate.py is assumed to exist |
| dataset path/hash / scored IDs | Data Files/support_emails.csv; SHA-256; G01–G24 only |
| fixture/schema path/version/hash | Concrete project_requirements/fixtures assets |
| decision version/approvals | Signed BLK-01/02/03 records |
| template version/hash/mode | Accepted reference set, approved-copy or evaluation-placeholder |
| extraction provider/model/deployment/revision | Pending Dev Lead selection |
| reply provider/model/deployment/revision | Pending Dev Lead selection |
| prompts/hash/version | Separate extraction and reply values |
| actual sampling, seed, response mode, token limits | Concrete values, supported controls and accepted exceptions |
| timeout/attempt/backoff/SDK retries | Concrete values; total budgets enforced |
| rubric/version; grader model/version or human reviewers | Concrete values; judge configuration separated from workflow |
| per-case result artifact | Metadata-only record IDs/status/attempts/check outcomes/word count/queue |
| totals/differences/approvals | Numerator/denominator for every metric, changed-case IDs, QA/PO decisions |

## 6. Baseline Approval

| Role | Decision required | Status |
|---|---|---|
| Dev Lead | Select exact models and supported controls; approve retry/timeout/limits | Pending |
| QA Lead | Verify manifest, unit/robustness tests, no data leakage and repeatable comparison | Pending |
| BA | Confirm decision/template versions match BRD/FRS | Pending |
| PO | Approve any restricted content-evidence exception, if requested | Not requested / no approval implied |

See [FRS §3 and §6](FRS_Support_Email_Triage.md#3-data-flow-and-orchestration), [Evaluation Plan](Evaluation_Plan_and_Scoring_Rubric.md) and [Phase 2 Backlog](Phase_2_Live_Pilot_Backlog.md).
