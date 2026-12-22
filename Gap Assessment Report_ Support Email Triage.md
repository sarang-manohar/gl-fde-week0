INTERNAL QUALITY & READINESS REVIEW 

# Gap Assessment Report: Support Email Triage 

Inconsistencies, Missing Dependencies, MVP Blockers, and Future Scope Deferrals 

|Client|Northbridge Financial Services|Client Contact|Jordan Ellis, Head of IT<br>Service Desk|
|---|---|---|---|
|Source Brief|Business case: support email triage<br>(simple), Dec 15, 2026|Reviewed Docs|BRD v1.0 & FRS v1.0 (Draft<br>for Review)|
|Audience|Project Team (BA, Dev, QA, PO)|Assessment<br>Date|December 20, 2026|



## 1. Executive Summary 

The project team accurately preserved the core architecture and business intent of the source brief when drafting BRD v1.0 and FRS v1.0. The four-stage pipeline (Extract, Validate, Route, Reply), seven-field JSON structure, priority tiers, ordered deterministic routing rules, and human-in-the-loop boundary are all translated faithfully. 

However, the documents are not yet build-ready for MVP development. A critical review uncovered internal and cross-document inconsistencies, missing technical dependencies, and unresolved sourcebrief ambiguities that would stall engineering and QA during implementation. To keep MVP delivery moving without blocking on extended client workshops, this report separates gaps into two tracks: MVP Blockers (must be resolved by the project team and client before build sign-off) and Future Scope (client confirmation items that can be deferred past the v1 evaluation/pilot MVP). 

### Key Readiness Determination 

8 inconsistencies, 6 missing dependencies, and 7 client-confirmation topics were identified. Only 3 client-confirmation topics are true MVP blockers; the remaining 4 topics are recommended for deferral to Future Scope (Phase 2 / Live Pilot). 

## 2. Summary of Findings 

|Category|Count|Highest Severity|Primary Impact|
|---|---|---|---|
|Cross-Document &<br>Internal Inconsistencies|8|Critical|Circular deployment gates, contradictory test<br>thresholds, and incomplete module contracts<br>prevent clean QA sign-off.|
|Missing Technical & Data<br>Dependencies|6|Critical|Missing static reply templates, unpassed email<br>text, and absent validation-failure routing halt<br>implementation.|
|MVP Blockers (Client<br>Confirmation Needed)|3|Critical|Ambiguous<br>missing_details triggers, tie-<br>breaking rules, and approved self-service text<br>block accurate routing and replies.|



Gap Assessment Report — Support Email Triage Automation 

Page 1 of 5 

|Category|Count|Highest Severity|Primary Impact|
|---|---|---|---|
|Future Scope (Post-MVP|4|Medium|Live inbox integration, PII/hosting governance,|
|Client Confirmation)|||agent UI workflow, and retention policy do not<br>block the v1 golden-set MVP.|



## 3. Cross-Document & Internal Inconsistencies 

The table below consolidates contradictions between the source business case, BRD v1.0, and FRS v1.0, alongside internal mismatches within each document. 

|ID|Area & Location|Severity|Inconsistency Found|Recommended Fix (v1.1)|
|---|---|---|---|---|
|INC-<br>01|Pilot Targets vs.<br>Launch Gate<br>(BRD §8 #8 vs.<br>Brief & FRS §5.3)|Critical|Brief defines <2h sorting, <30m<br>response, <8% wrong-team, and<br><5m on-call as targets for alater live<br>pilot. BRD §8 makes them pre-<br>deployment acceptance gates,<br>creating a circular blocker. FRS §5.3<br>excludes them.|Move BRD §8 #8 into a<br>separatePost-Deployment<br>Pilot Success Criteriasection<br>to align with the brief and<br>FRS §5.3.|
|INC-<br>02|MOD-REP Inputs &<br>Fact Rule<br>(FRS §2.4, FRS-<br>REP-01, -05, -08)|Critical|FRS-REP-01 passes only Validated<br>JSON + queue (no raw email text),<br>yet<br>FRS-REP-08 forbids facts<br>absent from the source email.<br>Meanwhile, Route outputs<br>reply_type(<br>FRS-RTE-09 ), but<br>Reply drops it and re-derives<br>branching.|Update<br>MOD-REP inputs to<br>include raw email text,<br>reply_type,and approved<br>static snippets (see DEP-01).|
|INC-<br>03|MOD-VAL Table vs.<br>FRs<br>(FRS §2.2.1 vs.<br>§2.2.2)|High|Table §2.2.1 specifies type checks<br>and allowed values for<br>known_issue,but numbered<br>requirements<br>FRS-VAL-01 to<br>08<br>omit<br>known_issuedomain<br>validation, nullable string checks,<br>extra-key rejection, and<br>missing_details element enums.|Align §2.2.2 with §2.2.1 and<br>add strict JSON Schema<br>rules: exactly 7 keys, allowed<br>enums, and array<br>deduplication.|
|INC-<br>04|Routing Accuracy<br>Threshold<br>(FRS AC-RTE-<br>03/04 vs. BR-NFR-<br>02)|High|Brief, BRD(<br>BR-NFR-02), and FRS<br>(<br>AC-REP-02)target ≥90%<br>team/routing accuracy. Yet<br>AC-RTE-<br>03 and<br>AC-RTE-04 mandate 100%<br>on golden emails with no distinction<br>between unit tests and end-to-end<br>evals.|Explicitly state<br>AC-RTE-01to<br>06run on mocked, pre-<br>labeled JSON (100% code<br>test); end-to-end evals use<br>≥90%.|
|INC-<br>05|Audit Logs vs.<br>Non-Storage<br>(FRS-NFR-02 vs.<br>FRS-NFR-05)|High|FRS-NFR-02 mandates logging<br>every step (extract, validate, route,<br>reply) for audit/debugging, while<br>FRS-NFR-05 prohibits storing email<br>content beyond the evaluation<br>session.|Log metadata only (ID,<br>timestamps, status codes,<br>queue) in standard logs;<br>redact raw email text and PII<br>by default.|



Gap Assessment Report — Support Email Triage Automation 

Page 2 of 5 

|ID|Area & Location|Severity|Inconsistency Found|Recommended Fix (v1.1)|
|---|---|---|---|---|
|INC-<br>06|Unsourced<br>Objective<br>OBJ-05<br>(BRD §2)|Medium|BRD adds<br>OBJ-05 targeting “emails<br>missing required details under 22%”<br>(baseline is 22%). This is not in the<br>brief and misattributes inbound user<br>behavior to a downstream triage tool.|Remove<br>OBJ-05 or reframe<br>it as ≥100% accurate routing<br>of incomplete emails to<br>needs-info.|
|INC-<br>07|Dropped BRD<br>Summary Gates<br>(BRD §8 vs. BRD<br>§6)|Medium|BRD §8 omits two explicit<br>requirements from §6: reply-type<br>accuracy ≥90% (<br>BR-NFR-03)and<br>prompt-injection neutralization(<br>BR-<br>NFR-09).|Add both items to BRD §8<br>acceptance summary so sign-<br>off covers 100% of BRD<br>NFRs.|
|INC-<br>08|Misplaced AC &<br>Terminology<br>(FRS AC-REP-03,<br>BRD OBJ-06)|Low|AC-REP-03sits under Reply but<br>checks only high-priority detection<br>(not reply wording per<br>FRS-REP-<br>03). BRD<br>OBJ-06 misuses “zero-<br>touch” (normally meaning fully<br>automated) for human review.|Update<br>AC-REP-03 to verify<br>reply text content; rename<br>OBJ-06 to “100% human-in-<br>the-loop review.”|



## 4. Missing Dependencies (Technical, Data & Process) 

The following dependencies are required for the project team to build, test, and run the v1 MVP pipeline reliably, but are currently absent from both the BRD and FRS. 

|ID|Missing<br>Dependency|Priority|Why It Matters|Owner & MVP<br>Resolution|
|---|---|---|---|---|
|DEP-<br>01|Approved Static<br>Reply Templates &<br>Self-Service Steps|Critical|Rule 3 (<br>password_reset ,<br>account_unlock ) and Rule 4 (“what<br>happens next”) require text that is not in<br>the sender’s email. Without static<br>templates, LLM Call #2 will hallucinate<br>steps or fail<br>FRS-REP-08 .|BA / Client:Supply<br>approved IT Service<br>Desk snippets as<br>reference input to<br>MOD-<br>REP(see BLK-03).|
|DEP-<br>02|Validation-Failure &<br>Error Fallback Path|Critical|FRS-VAL-07stops invalid emails from<br>routing, and<br>FRS-NFR-03 forbids<br>crashing, but neither defines what<br>happens next (retry, manual queue, or<br>agent alert). Emails risk silent loss.|Dev Lead:Add 1<br>bounded extraction retry;<br>route persistent failures<br>to a<br>manual-triage<br>fallback queue with error<br>code.|
|DEP-<br>03|Ground-Truth Labels<br>for<br>G01–G24|High|support_emails_with_replies.csv<br>has only<br>id ,<br>email , and<br>expected_reply . Module tests (<br>AC-<br>EXT,<br>AC-RTE ) assume expected JSON<br>fields and queues that do not exist in the<br>CSV.|QA Lead:Create a<br>companion test-fixture<br>JSON mapping<br>G01–<br>G24to expected fields,<br>queue, and reply type.|
|DEP-<br>04|Prompt-Injection<br>Guardrail on<br>MOD-<br>REP|High|FRS-EXT-12protects LLM Call #1, but<br>untrusted email text flows (via<br>summary<br>and raw email) into LLM Call #2 with<br>zero guardrail requirements against<br>tone/link hijacking.|Dev Lead:Duplicate<br>data-only delimiter<br>framing and instruction-<br>ignoring rule in<br>MOD-REP<br>and extend<br>AC-EXT-08 .|



Gap Assessment Report — Support Email Triage Automation 

Page 3 of 5 

|ID|Missing Dependency|Priority|Why It Matters|Owner & MVP Resolution|
|---|---|---|---|---|
|DEP-<br>05|LLM Configuration &<br>Governance Baseline|Medium|Eval repeatability(<br>AC-BIZ-05 )<br>depends on model version<br>pinning, temperature setting,<br>structured JSON mode,<br>timeout/retry limits, and prompt<br>version control—none of which<br>are defined.|Dev Lead:Document pinned<br>model ID,<br>temperature=0 ,<br>timeout thresholds, and<br>prompt version tagging in<br>FRS NFRs.|
|DEP-<br>06|Evaluation Rubrics &<br>Hard-Case Specs|Medium|FRS omits requirements for<br>“informal email with typos” and<br>objective definitions for “polite,”<br>“single sentence,” and “under<br>120 words” (<120 vs. ≤120,<br>greeting/sign-off inclusion).|QA / BA:Attach a 1-page<br>scoring rubric for LLM-as-<br>judge / human graders and<br>add an AC for typo-resilient<br>extraction.|



## 5. MVP Blockers — Client Confirmation Required 

These three topics originate from ambiguities in the source business case that the BRD and FRS left unresolved. Because they directly alter extraction prompts, deterministic routing outcomes, and reply accuracy on the <mark>G01–G24</mark> golden set, they must be confirmed with Jordan Ellis before MVP build completion. 

|ID|Blocker Topic|Why It Blocks the MVP|Default Assumption (If<br>Unanswered)|
|---|---|---|---|
|BLK-<br>01|missing_details<br>Trigger Rules &<br>error_message<br>Schema|error_message is allowed inside<br>missing_details , yet is not one of the 7<br>extracted JSON fields. Without clear rules<br>onwhen<br>affected_user ,<br>device_or_system , or<br>error_message<br>are required, Rule 2 (<br>needs-info)will<br>hijack password resets, general questions,<br>and lost-laptop reports.|Treat sender as<br>affected_userif first-<br>person; require<br>error_message onlyfor<br>software/hardware fault<br>reports, not access resets,<br>questions, or security alerts.|
|BLK-<br>02|Tie-Breaking for Multi-<br>Problem Emails|The golden set explicitly includes an email<br>with two problems, but no document<br>specifies which<br>priorityor<br>category<br>wins when a single email spans two teams<br>or severities.|Assign highest applicable<br>priority ; assign<br>categoryof the higher-<br>severity (or first-stated) issue;<br>mention both issues in the<br>one-sentence<br>summary .|
|BLK-<br>03|Approved Self-Service &<br>“Next Steps” Text|Without client-approved reset/unlock<br>instructions and team-specific next-step<br>descriptions,<br>MOD-REPcannot satisfy Rule<br>3 and Rule 4 without inventing procedural<br>facts.|Use placeholder tokens (e.g.,<br>[Self-Service Portal<br>URL],<br>[Team SLA])in v1<br>MVP evaluation drafts until<br>client supplies final copy.|



Gap Assessment Report — Support Email Triage Automation 

Page 4 of 5 

## 6. Future Scope — Deferred Client Confirmations (Non-Blockers) 

The following topics require client confirmation before a production live pilot, but do not block building or evaluating the v1 MVP against the 24-email golden set ( <mark>support_emails_with_replies.csv</mark> ). They should be logged as Future Scope (Phase 2) to keep MVP delivery lean. 

|ID|Future Scope Item|Client Question / Decision Needed|Why Safe to Defer Past<br>MVP|
|---|---|---|---|
|FUT-<br>01|Automated Inbox &<br>Ticketing Integration|How will live emails enter the pipeline<br>(SMTP/IMAP, webhook, Graph API) to meet<br>the <5 min urgent on-call pilot SLA, and will<br>drafts push into an ITSM tool?|MVP operates on static text<br>input from the CSV dataset;<br>BRD §3.2 already excludes<br>live email server connectivity<br>in v1.|
|FUT-<br>02|Agent Review, Edit &<br>Override UX|What interface will service desk agents use<br>to inspect extracted metadata, edit/approve<br>draft replies, log overrides, and manually<br>reroute misclassified tickets?|MVP proves pipeline<br>accuracy and outputs draft<br>text for review; UI design<br>belongs to pilot deployment<br>planning.|
|FUT-<br>03|Data Privacy, Hosting &<br>Retention Policy|Given financial-services context and<br>security-incident emails (e.g., lost laptops<br>with company data), which LLM hosting tier,<br>PII redaction, and audit retention windows<br>apply?|MVP uses the<br>fictional/illustrative<br>Northbridge dataset with no<br>real customer or employee<br>PII.|
|FUT-<br>04|Operational SLAs, Cost<br>& Availability|What are target per-email latency, daily LLM<br>spend caps, fallback procedures during<br>LLM outages, and multi-language roadmap<br>requirements?|Batch evaluation of 24<br>English golden emails<br>requires no high-availability<br>failover or real-time SLA<br>enforcement.|



## 7. Immediate Action Sequence 

1. Patch BRD v1.1 & FRS v1.1 (Project Team — Internal): Resolve <mark>INC-01</mark> through <mark>INC-08</mark> and document technical specifications for <mark>DEP-02</mark> through <mark>DEP-06</mark> . This removes all internal spec contradictions without waiting on the client. 

2. 30-Minute MVP Blocker Sign-Off (With Jordan Ellis): Confirm <mark>BLK-01</mark> , <mark>BLK-02</mark> , and <mark>BLK-03</mark> (or formally accept the default assumptions above so prompt engineering and unit testing can start immediately). 

3. Log Future Scope Backlog (Product Owner): Add <mark>FUT-01</mark> through <mark>FUT-04</mark> to the Phase 2 / Live Pilot discovery backlog and keep them explicitly decoupled from v1 MVP acceptance sign-off. 

Gap Assessment Report — Support Email Triage Automation 

Page 5 of 5
