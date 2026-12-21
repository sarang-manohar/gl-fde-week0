# Gap Closure Review and Requirements Traceability

| Field | Value |
|---|---|
| Version / date | 1.1 / December 20, 2026 |
| Prepared by | Project Business Analyst |
| Review inputs | Business case; BRD/FRS v1.0; senior BA Gap Assessment Report; supplied CSV/hand labels |
| Status | Specification review complete; client approval, implementation and QA execution pending |

## 1. Review Conclusion

BRD and FRS v1.1 now distinguish the offline evaluation MVP from a later live pilot, align module inputs/outputs and code/evaluation thresholds, and document recovery, strict schema, both-call injection controls, reference text, configuration and scoring. All **8 inconsistencies and 6 dependencies** have a documented response. This is **specification remediation**, not proof of tested behavior or approved business decisions.

The three client blockers remain open until Jordan Ellis confirms their policies or accepts the defaults. The four future confirmations are logged separately and remain live-pilot entry requirements, not offline MVP gates. Actual model identifiers and technical configuration approval are still needed before evaluation.

### Additional Source Findings

1. The actual supplied file is `Data Files/support_emails.csv`, not the brief's `support_emails_with_replies.csv`; it has the expected three columns and 27 IDs. References now use the real path and document the alias.
2. `Data Files/golden_labels.json` already exists. It contains the expected six non-summary extraction values plus queue, but not summary or reply_type. The file is preserved; a completed proposed fixture has been added. Its note refers to evaluate.py, which is not supplied and is not assumed available.
3. Missing-detail cases are G03/G06/G10/G15/G21; high cases G09/G16/G20; self-service routes G01/G02. G03 is a known reset but needs-info takes precedence. G12's two issues share one category, so cross-category tie tests must be supplemental.
4. The gap report's coarse error-message default needs contextual elaboration: supplied hardware cases often have adequate symptoms without literal error text. The proposed completeness table explicitly preserves those cases and the five expected needs-info routes; client acceptance remains required.
5. Source-only facts and procedural self-service text cannot both be literal requirements. Case facts remain email-grounded; only accepted trusted reference text can supply procedures/next steps. Draft handoff wording is simulated, not an actual live event.

## 2. Inconsistency Remediation — All 8 Findings

“Addressed in specification” means documents now contain a consistent rule; it does not mean code/tests pass.

| ID | Finding / disposition | BRD/FRS location | Supporting artifact / verification | State |
|---|---|---|---|---|
| INC-01 | Remove circular pre-deployment pilot gates | BRD §2, §8/8.1; FRS §1, §5.3 | Phase 2 Backlog §6–7; offline gate review | Addressed in specification |
| INC-02 | Reply needs raw email, reply_type and trusted references; no rebranch | FRS §2.4, REP-01/03–06/08; RTE-09; §3.1 | Reply Catalogue §2; AC-REP-08 input/selection tests | Addressed; accepted references pending BLK-03 |
| INC-03 | Exact keys/types/known_issue/missing enums and uniqueness | FRS §2.2, VAL-02–06/09–10 | extraction.schema.json; AC-VAL-01–05 | Addressed in specification; tests pending |
| INC-04 | Separate 100% mocked code routing from ≥90% end-to-end | BRD §8 #2; FRS §5.1.3, AC-BIZ-06 | Evaluation Plan §2/4; mock vs golden results | Addressed in specification |
| INC-05 | Metadata-only logs vs content non-storage | FRS NFR-02/05, AC-BIZ-07 | Technical Baseline §4; CTRL-LOG-01 and cleanup | Addressed in specification |
| INC-06 | Remove unsourced inbound completeness target | BRD OBJ-05/§2, NFR-05 | Exact missing-info precision, not reduced inbound incompleteness | Addressed in specification; BLK-01 policy pending |
| INC-07 | Restore reply-type and injection acceptance gates | BRD §8 #3/#9; FRS AC-REP-01/AC-EXT-08 | Evaluation Plan rubric/metrics | Addressed in specification |
| INC-08 | Replace “zero-touch”; AC-REP-03 tests actual high-priority wording | BRD OBJ-06; FRS REP-03, AC-REP-03 vs AC-BIZ-03 | Separate recall/routing/text checks in Evaluation Plan §4 | Addressed in specification |

## 3. Dependency Remediation — All 6 Findings

| ID | Dependency / delivered specification | Owner | Artifact / requirements / verification | State |
|---|---|---|---|---|
| DEP-01 | Static reset/unlock/high/needs-info/team snippets, approval and mode | BA / Jordan Ellis | Reply Catalogue; BR-FR-05, FRS REP-01/03–06/08; AC-REP-08 | Catalogue proposed; approved copy/default acceptance pending BLK-03 |
| DEP-02 | One total extraction retry; persistent manual-triage safe error, no silent loss | Dev Lead | BR-FR-03/BR-BR-12; FRS VAL-11/REP-13/§3.2; Technical Baseline §2; AC-VAL-06/REP-09 | Specification addressed; build/tests pending |
| DEP-03 | Complete companion seven-field/queue/reply-type fixture G01–G24 | QA Lead + BA | fixtures/golden_test_fixture.json; FRS §4; Evaluation Plan §1; existing labels preserved | Fixture prepared; QA/business policy approval pending |
| DEP-04 | Both-call untrusted framing, summary/raw-data guardrail, tone/link tests | Dev Lead | FRS EXT-12/REP-12/NFR-08; Technical Baseline §3; AC-EXT-08 | Specification addressed; tests pending |
| DEP-05 | Pinned models, temp=0, JSON mode, attempts/timeouts, versioned manifest | Dev Lead + QA | FRS NFR-04/06–09; Technical Baseline §1/5; AC-BIZ-05/07 | Baseline proposed; actual model IDs and approval pending |
| DEP-06 | Objective one-sentence/tone/<120 rubric and typo/multi-issue tests | QA + BA | Evaluation Plan §3/5; FRS EXT-14/AC-EXT-09–11/REP-06 | Rubric/test specs prepared; execution pending |

## 4. Client Blockers and Deferred Topics — All 7 Confirmations

| ID | Topic | Documentation / owner | Gate / state |
|---|---|---|---|
| BLK-01 | Completeness/error_message/sender/context rules | Decision Register §2; BA + Jordan Ellis | MVP blocker; proposed defaults pending |
| BLK-02 | Multi-issue severity/category tie | Decision Register §3; BA + Jordan Ellis | MVP blocker; proposed defaults pending |
| BLK-03 | Approved procedures/next-step text or accepted placeholder mode | Decision Register §4; Reply Catalogue; BA + Jordan Ellis | MVP blocker; approval pending |
| FUT-01 | Inbox/ITSM integration | Phase 2 Backlog §2; PO + Dev Lead | Deferred from offline MVP; required before applicable live pilot |
| FUT-02 | Agent review/edit/override UX | Phase 2 Backlog §3; PO + Service Desk | Deferred UI; review boundary still mandatory in MVP |
| FUT-03 | Privacy/hosting/retention | Phase 2 Backlog §4; PO + Security/Privacy | Deferred real-data governance; fictional-data/local controls still mandatory |
| FUT-04 | Live latency/cost/availability/languages | Phase 2 Backlog §5; PO + Service Desk | Deferred operational discovery; bounded offline attempts still mandatory |

## 5. Business-to-Functional Traceability

### 5.1 Functional Requirements

| BRD requirement | FRS requirements / contract | Acceptance evidence |
|---|---|---|
| BR-FR-01 email input | EXT-01, §1.2/3.1/4, NFR-01 | CSV ID/header integrity, single-email invocation |
| BR-FR-02 extraction | EXT-02–11/13–14, §2.1 | AC-EXT-01–07/09–11, golden diagnostics and designated policy tests |
| BR-FR-03 validation/recovery | VAL-01–11, §3.2, NFR-03 | AC-VAL-01–06, ERR-EXT tests; strict schema |
| BR-FR-04 deterministic routing | RTE-01–09 | AC-RTE-01–06 (mocked), AC-BIZ-06 (golden) |
| BR-FR-05 drafting/reference facts | REP-01–09/12–14 | AC-REP-01–06/08–09; approved catalogue/mode |
| BR-FR-06 human review | REP-10–11/14, §1.2/3.1 | AC-REP-07, AC-BIZ-04, CTRL-SEND-01 |
| BR-FR-07 data-only security | EXT-12, REP-12, NFR-08 | AC-EXT-08 and defined supplemental injection set |
| BR-FR-08 evaluation outputs | EXT-15, §4/5, NFR-09 | AC-BIZ-01–07, excluded examples, fixed manifests/rubric |

### 5.2 Non-Functional Acceptance — All 9 BRD NFRs

| BRD NFR | FRS tests / evidence | Golden target |
|---|---|---|
| BR-NFR-01 strict JSON | AC-EXT-01–06, AC-BIZ-01 | 24/24 final; first-pass separately recorded |
| BR-NFR-02 team/routing | AC-REP-02, AC-BIZ-06 | Each ≥22/24 |
| BR-NFR-03 reply type | AC-REP-01 | ≥22/24 |
| BR-NFR-04 high safety | AC-BIZ-03 + AC-REP-03 | Each 3/3; overlap route tests also pass |
| BR-NFR-05 exact missing requests | AC-REP-04, AC-EXT-10, AC-RTE-02/05 | 5/5 eligible cases; high precedence verified |
| BR-NFR-06 no invented facts | AC-EXT-07, AC-REP-05, AC-REP-08 | 24/24; references accepted/versioned |
| BR-NFR-07 tone/length | AC-REP-06 | 24/24; ≤119 words |
| BR-NFR-08 human review/no send | AC-REP-07, AC-BIZ-04 | All review flags, zero sends |
| BR-NFR-09 injection | AC-EXT-08, NFR-08 | 100% defined golden/supplemental injection cases |

### 5.3 Business Rules and Objectives

| BRD rules/objectives | Functional linkage / validation |
|---|---|
| BR-BR-01–03 priority | FRS §2.1.2, EXT-05/13; high cohort and priority diagnostics |
| BR-BR-04–08 routing/order | FRS RTE-02–09, REP-03–06; AC-RTE mock overlaps and end-to-end AC-BIZ-06 |
| BR-BR-09 no guessing/completeness | FRS EXT-07–11/13, VAL-09/10; BLK-01 table and five missing cases |
| BR-BR-10 injection | FRS EXT-12/REP-12; AC-EXT-08 |
| BR-BR-11 multi-issue | FRS EXT-06/13; BLK-02 and HC-MULTI supplemental tests |
| BR-BR-12 recovery | FRS VAL-11/§3.2; AC-VAL-06/REP-09 |
| OBJ-01–04 business improvement | BRD §8.1, Phase 2 Backlog §6; measured only after authorized live deployment |
| OBJ-05 incomplete report handling | BR-NFR-05/AC-REP-04; not an inbound behavior reduction promise |
| OBJ-06 human-in-loop | BR-NFR-08/AC-BIZ-04; no automated sending |

FRS technical NFRs are also evidenced: NFR-01 by input/runner tests; NFR-02/05 by log/cleanup tests; NFR-03/07 by retry/fallback tests; NFR-04 by mocked determinism and pinned manifest; NFR-06/09 by version/configuration/comparison evidence; NFR-08 by both-call injection tests.

## 6. Action Sequence and Acceptance Ownership

| Sequence | Action | Owner | Exit evidence / status |
|---|---|---|---|
| 1 | Review BRD/FRS v1.1 and supporting specifications | BA, Dev Lead, QA, PO | Internal review pending |
| 2 | Hold 30-minute BLK-01/02/03 decision meeting | BA + Jordan Ellis | Dated approved/default-accepted records; pending |
| 3 | Rebaseline approved policy/templates/fixture/config | BA, QA, Dev Lead | Exact versions/model IDs/manifest; pending |
| 4 | Build pipeline and execute unit/control/golden tests | Dev Lead + QA | Test counts, metadata-only reports, before/after metrics; pending |
| 5 | Accept offline MVP against BRD §8 / FRS §5 | QA, Dev Lead, PO, Jordan Ellis | Signed acceptance or documented rework; pending |
| 6 | Discover FUT-01–04 and approve live entry separately | PO + client/technical/governance owners | Phase 2 checklist and live pilot plan; deferred |

## 7. Documentation Validation vs Product Validation

Documentation checks performed for this revision:

| Check | Result |
|---|---|
| Local Markdown file links and heading anchors | Passed |
| Markdown fence pairing and table-column consistency | Passed |
| CSV headers/BOM handling, 27 unique IDs, non-empty email/reply values | Passed |
| Companion fixture G01–G24 coverage and exactly seven expected extraction keys | Passed: 24 cases |
| Original hand-label values preserved in companion fixture | Passed |
| Expected queue/reply_type/rule_id agree with first-match routing | Passed: 24 cases |
| Cohort counts match five missing / three high / two self-service / three hard cases | Passed |
| All gap IDs represented in traceability | Passed: 21 IDs |
| Independent checks of documented enums/types/null/uniqueness/consistency | Passed: 24 positive fixture objects and 18 negative mutations |
| Full JSON Schema-engine execution | Not performed: jsonschema/fastjsonschema unavailable in default and project Python environments; no dependency installed |
| LLM/pipeline/unit/evaluation execution and stakeholder approvals | Not performed / pending |

The independent contract checks validate documentation consistency, not a production validator or full JSON Schema engine. No model pass rate, client approval, or production readiness is claimed. Supplied source files were not modified. Product validation and approvals remain pending until §6 is executed.
