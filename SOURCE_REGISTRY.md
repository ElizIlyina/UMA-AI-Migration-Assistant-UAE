# AI Migration Assistant — UAE
## Official Source Registry and Validation Policy

**Status:** Registry specification and candidate list; not yet verified source inventory | **Version:** 0.1  
**Scope:** Dubai-first detail; architecture supports all seven emirates.

## 1. Purpose
The registry is the controlled catalogue of sources that may support administrative guidance. Listing an authority below identifies a candidate owner/domain only. It does not confirm a particular page, endpoint, API, access permission, current rule or integration.

## 2. Registry record schema
| Field | Meaning |
|---|---|
| `source_id` | Internal UUID |
| `authority_name` | Official authority/provider name |
| `title` | Page/service/document title |
| `canonical_url` | Exact public URL after manual verification |
| `jurisdiction` | Federal or emirate |
| `emirate_scope[]` | Applicable emirate(s), or `all` only when source says so |
| `topic_tags[]` | Residency, labour, housing, healthcare, utilities, etc. |
| `source_type` | Law/regulation, official service page, official FAQ, official announcement, guidance |
| `language` | en/ar/other |
| `access_method` | Manual review, permitted public page retrieval, documented API |
| `officiality_status` | official, secondary, unverified |
| `retrieved_at` | Last successful retrieval timestamp |
| `last_verified_at` | Human verification date |
| `published_at` | Source publication date if stated |
| `validity_status` | current, stale, unavailable, conflicting, unverified |
| `content_hash` | Detect content changes |
| `review_owner` | Internal reviewer/role |
| `review_notes` | Scope, limitations and caveats |

## 3. Candidate authorities (verification required)
| Candidate authority | Potential domain | Initial scope to verify |
|---|---|---|
| Federal Authority for Identity, Citizenship, Customs & Port Security (ICP) | Federal identity, entry/residency services | Exact service pages, applicability and language |
| General Directorate of Residency and Foreigners Affairs — Dubai (GDRFA Dubai) | Dubai residency/entry services | Dubai-specific processes and official service guidance |
| Ministry of Human Resources and Emiratisation (MOHRE) | Labour and employment services | Which employment situations and service steps are covered |
| Dubai Land Department (DLD) | Dubai real estate/tenancy-related information | Official tenancy/real-estate pages and current scope |
| Relevant Dubai government authorities | Government service routing | Authority ownership for each topic |
| Relevant emirate-level authorities in other six emirates | Local services | Add only after emirate-specific verification |
| Official utility/service providers | Utilities and settlement | Exact provider and service coverage by emirate |

Do not populate fabricated URLs. During implementation, record exact URLs only after opening and reviewing the relevant official page.

## 4. Source acceptance workflow
1. Identify a user task and the exact claim requiring support.
2. Search for the responsible authority and official page.
3. Verify domain ownership and page context.
4. Confirm jurisdiction, emirate applicability, topic and language.
5. Record exact URL, page title, publication/update date if present, retrieval timestamp and access method.
6. Check whether the content is current and whether it refers to a specific applicant category.
7. Have a reviewer approve the source for the relevant topic.
8. Re-check on a scheduled cadence and when content hash changes.
9. Mark unavailable/stale/conflicting sources; do not silently continue using them as current.

## 5. Freshness policy (initial proposed defaults)
These are internal review targets, not government update guarantees:
- High-impact residency/labour requirements: review at least every 30 days and on detected change.
- Other administrative service pages: review at least every 90 days.
- General orientation content: review at least every 180 days.
- Any page with explicit expiry/effective date: use that date and flag when passed.
- If retrieval fails, preserve last successful snapshot but mark it stale/unavailable according to policy; show retrieval/verification dates.

## 6. Evidence rules
- Official page outranks secondary commentary for the authority's own process.
- A federal source must not be assumed to override a Dubai-specific service page without checking scope.
- Secondary sources may help discovery but cannot alone substantiate a definitive government requirement in MVP.
- Distinguish a webpage from an official API. Public page retrieval is not API integration.
- Store the smallest useful excerpt and metadata; respect terms, robots/access restrictions and copyright.
- Cite material claims with source title, authority, exact URL, retrieval date and status.
- If evidence is absent, conflicting or stale, say so and ask the user to verify with the authority.

## 7. Initial Dubai-first research backlog
1. Map common newcomer questions to responsible federal/Dubai authority.
2. Verify ICP and GDRFA Dubai pages for relevant residency/entry topics without assuming a route.
3. Verify MOHRE content for employment-related questions.
4. Verify DLD material for tenancy/housing navigation.
5. Identify official Dubai government service directories for service routing.
6. Add utility/healthcare authority sources only for clearly defined workflows.
7. Record a source coverage matrix: question → authority → source page → emirate scope → last verified → gaps.

## 8. Registry release gate
A source is `approved` only when authority, exact URL, jurisdiction, topic, language, access method, verification date and review notes are populated. No claim of complete UAE coverage until all relevant emirate/topic combinations are evidenced.
