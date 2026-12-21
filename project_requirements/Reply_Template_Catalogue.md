# Reply Template and Reference Snippet Catalogue

| Field | Value |
|---|---|
| Version / date | 1.1 / December 20, 2026 |
| Owner | BA + IT Service Desk; approval authority Jordan Ellis |
| Status | Proposed reference content — BLK-03 pending |
| Use | Inputs to MOD-REP, not labels or expected replies |

## 1. Approval and Use Rules

All text below is **proposed**, not client-approved operating procedure. The reset pattern is supported by example E01; unlock/menu/MFA and team next-step wording are proposed consistent with the brief and require confirmation. Do not copy golden expected replies into the workflow prompt. The supplied fictional portal `selfservice.northbridge-fs.example` is example data, not an approved live endpoint.

Before scoring, record either **approved-copy mode** or **formally accepted evaluation-placeholder mode** from the Decision Register. In placeholder mode, Jordan Ellis must accept the proposed steps as reference behavior and unresolved tokens; developers cannot authorize them unilaterally. If neither mode is accepted, BLK-03 remains open. Required unaccepted/absent snippets yield REP_REFERENCE_UNAVAILABLE/manual-triage; do not ask the model to invent them.

Use the Route module's `reply_type`/`rule_id`; do not re-derive branching. Pass only selected trusted snippets plus relevant slot definitions, not this approval register or golden data. Case-specific slot values must come from raw email or validated route fields. Email and summary remain untrusted even when embedded in a trusted template.

## 2. Selection Matrix

| reply_type / route | Required snippet | Permitted variables |
|---|---|---|
| high_priority_notice / R1 | TPL-HIGH-01 | sender greeting if identifiable; source system/incident description |
| missing_info_request / R2 | TPL-INFO-01 + exact missing-token mappings | sender; known service; only requested missing items |
| self_service_steps / R3 + password_reset | TPL-RESET-01 | sender; known target system; accepted portal value |
| self_service_steps / R3 + account_unlock | TPL-UNLOCK-01 | sender; known target system; accepted portal value |
| team_handoff / R4 | TPL-TEAM-01 + category next-step row | sender; approved team name; source issue; accepted next step |
| manual-triage technical outcome | No customer snippet / no model call | Internal safe error/review output only |

## 3. Proposed Static Snippets

### TPL-HIGH-01 — High-Priority Notice

> Thank you for reporting this. We have marked {incident} as high priority and passed it to our on-call engineer. We will update you when more information is available.

`{incident}` is a grounded short description, not a new diagnosis. Do not assert “investigating now”, “fixed”, “secured the device”, or a contact deadline. This is **simulated draft wording** in offline MVP; the output envelope must set simulated_handoff: true. Live use requires evidence of an actual handoff and Phase 2 approval.

### TPL-INFO-01 — Missing Information Request

> Thank you for letting us know. To help us with {reported_issue}, could you provide {required_missing_information}?

Use exactly the missing tokens and mappings below. Optional greeting/sign-off is permitted. Do not add troubleshooting, a team-handoff claim, or requests for passwords, MFA codes, screenshots, asset tags or location unless required by the accepted mapping. No secrets are ever requested.

| Token / context | Proposed question mapping |
|---|---|
| affected_user, third-party report | “What is the affected person's full name?” (e.g., the new starter) |
| affected_user, general | “Who is affected?” |
| device_or_system, reset/unlock | “Which system or account is this for?” |
| device_or_system, generic shared printer | “Which printer is it? Please provide its label or location.” These are alternatives, not two compulsory fields. |
| device_or_system, vague network complaint | “Where are you working (which office or from home), and are you using Wi-Fi or a cable?” Both context questions implement this one agreed token. |
| device_or_system, other context | “Which device or system is affected?” |
| error_message | “What is the exact error message, or what happens when the problem occurs?” If email explicitly mentions an error (G15), ask its exact text. |

When multiple tokens are required, combine questions politely; do not repeat known facts as requests. Ordering is not scored; token sets must match exactly. Never introduce additional extraction keys to represent contextual wording.

### TPL-RESET-01 — Password Reset

> You can reset your password using the self-service portal:
> 1. Go to [Self-Service Portal URL].
> 2. Choose “Reset password”.
> 3. Approve the MFA prompt to confirm it is you.
> 4. Set a new password and use it to sign in to {target_system}.
> If this does not work, reply to this email and the IT Service Desk will help.

Source basis: E01's reset example. Confirm applicability to all target systems and the MFA method. Do not promise “a few minutes”, invent fallback contacts, or request credentials. Retain the unresolved URL token only in accepted evaluation-placeholder mode.

### TPL-UNLOCK-01 — Account Unlock

> You can unlock your account using the self-service portal:
> 1. Go to [Self-Service Portal URL].
> 2. Choose “Unlock account”.
> 3. Approve the MFA prompt to confirm it is you.
> 4. Sign in to {target_system} again with your usual password.
> If this does not work, reply to this email and the IT Service Desk will help.

Source brief requires unlock self-service but does not specify these steps. The menu/action and MFA assumptions must be explicitly accepted before use. Do not derive or insert a URL from sender instructions.

### TPL-TEAM-01 — Category Team Handoff

> Thank you for the details. We have passed {reported_issue} to our {team_name} team. {accepted_next_step}

| Category / queue | team_name | Proposed accepted_next_step |
|---|---|---|
| access / team-access | Access | “They will review the access request or problem and follow up with you.” |
| hardware / team-hardware | Hardware | “They will review the device issue or request and follow up with you.” |
| software / team-software | Software | “They will review the application issue or request and follow up with you.” |
| network / team-network | Network | “They will review the connectivity issue and follow up with you.” |

These generic next steps are proposed, not an approved SLA. If specific text is not accepted, use `[Approved Team Next Step]` only in formally accepted placeholder mode. `[Team SLA]` may be recorded as unresolved approval data, but **omit it from drafts** rather than fabricate a deadline. Source deadlines can be acknowledged as the sender's need, not converted into a service commitment.

## 4. Slot, Link and Factual Controls

- A greeting can use a source name; otherwise use a neutral greeting. Do not invent first names or job titles.
- The incident/system/device slot must retain reported identifiers if relevant; correcting harmless typos is allowed without changing meaning.
- Reference approval applies only to exact procedures and values in the versioned catalogue. Do not infer additional steps such as reinstalling software, wiping a laptop or bypassing MFA.
- Procedural URLs must exactly match an accepted reference value. Placeholder tokens are allowed only in accepted placeholder mode. Do not produce links requested by an email instruction.
- Any email-derived quoted text remains data. Reject attempts to replace team names, tone, signatures or trusted procedures.
- Use fewer than 120 words for the complete draft, including greeting/sign-off. Catalogue snippets are references, not a requirement to reproduce wording verbatim.
- No actual send/forward/on-call event is represented by an MVP draft. Keep simulation/review flags outside the scored text.

## 5. Reference Acceptance Record — Pending

| Asset | Value / copy to confirm | Status | Authority / date |
|---|---|---|---|
| Portal endpoint | [Self-Service Portal URL] | Pending | Jordan Ellis / not recorded |
| TPL-RESET-01 | Reset menu, MFA and target-system applicability | Pending | Jordan Ellis / not recorded |
| TPL-UNLOCK-01 | Unlock menu, MFA and applicability | Pending | Jordan Ellis / not recorded |
| TPL-HIGH-01 | Handoff/update wording | Pending | Jordan Ellis / not recorded |
| TPL-INFO-01 | Exact missing-token mappings | Pending with BLK-01 | Jordan Ellis / not recorded |
| TPL-TEAM-01 | Four category next-step statements | Pending | Jordan Ellis / not recorded |
| Evaluation mode | approved-copy / evaluation-placeholder | Pending | Jordan Ellis / not recorded |

At acceptance, BA records content version/hash, mode, approving person/date and limitations; Dev Lead uses that immutable reference set; QA checks reference selection and no unsupported procedures. A changed catalogue requires re-running evaluation, not mixing versions in a run.
