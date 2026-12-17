# UMA — Data, Security, Privacy, and Limitations

## 1. Data categories currently handled

### Intake profile data
The intake API schema supports preferred language, target emirate/city, origin country, migration goal, arrival status, household/employment descriptors, budget range, planned move date, timeline urgency, housing type, document status, notes, and additional preferences.

### Assistant messages
The browser dashboard stores chat history in localStorage. This is local to the current browser profile and is not equivalent to encrypted server-side account storage.

### Documents
The dashboard contains document checklist and file-selection UI elements. The MVP does not constitute a secure document vault or a verified backend document-upload/processing service.

## 2. Data minimization rules

Do not request or store:
- Passport numbers or passport scans.
- Emirates ID numbers or scans.
- Payment-card details, passwords, authentication tokens, or other secrets.
- Sensitive document contents unless a future, separately reviewed workflow explicitly requires them.

For the competition demo, use fictional applicant data.

## 3. Current security posture

| Control | MVP state |
|---|---|
| Request validation | Pydantic schemas |
| Database | PostgreSQL via SQLAlchemy async |
| Schema migrations | Alembic |
| CORS | Configured from application settings; restrict to intended origins |
| Authentication | Not implemented |
| Authorization / tenant isolation | Not implemented |
| Rate limiting | Not confirmed/implemented in MVP |
| Encryption at rest | Depends on local/deployment infrastructure; not claimed by application |
| TLS | Must be provided by deployment/reverse proxy; local dev is not production TLS |
| Audit logging with redaction | Not a complete production feature |
| Secure file storage | Not implemented |
| Backup/restore | Deployment responsibility; no production guarantee |
| Secrets | Keep in environment configuration; never commit `.env` |

## 4. Safe demo procedure

1. Use a fictional applicant profile.
2. Do not type real identity numbers or upload real documents.
3. Hide terminal windows that may show environment variables or database connection strings.
4. Use demo accounts/data only; no real user accounts exist in this MVP.
5. Do not present sample job or housing cards as live offers.
6. Do not claim that UMA has submitted an application, booked accommodation, or contacted an authority.

## 5. Responsible AI and immigration guidance

- UMA provides informational organization and preliminary guidance only.
- It does not provide legal advice or make immigration decisions.
- It cannot guarantee visa eligibility, job offers, residence approval, tenancy availability, fees, or processing times.
- Nationality, emirate, free-zone status, employer, document origin, and individual circumstances may change requirements.
- Official sources should be checked directly before decisions.
- A registered source URL is not the same as a live-verified source.
- Missing facts should remain unknown and be requested from the user; they must not be inferred.

## 6. Required before real-user launch

- Authentication, authorization, account recovery, and user-scoped access controls.
- Consent and privacy notice with purpose limitation.
- Retention, export, correction, and deletion workflows.
- TLS, encryption/key management, secrets manager, and secure deployment configuration.
- Rate limits, abuse protection, request-size limits, dependency scanning, and security testing.
- Redacted structured audit events and incident response.
- Backups and tested recovery procedures.
- Review of UAE privacy/data-protection obligations, data residency, cross-border transfers, and vendor terms.
- Security and legal review of any LLM or external source integration.
- A documented process for verifying and updating official sources.

This document describes the current MVP boundary; it is not a certification or compliance assessment.
