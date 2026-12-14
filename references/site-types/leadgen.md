# Lead gen and service businesses

Agencies, consultants, contractors, lawyers, accountants, training providers. Goal: inquiries and contact.

## Priorities

1. One page per service, not all services on one page
2. Proof: case studies, references, team, certifications
3. Conversion paths that work and are measurable
4. Local signals if the service area is regional (see also `local.md`)

## Services

- Per service: what it is, who it is for, approach, result, a price indication or what determines the price, FAQ, call to action.
- Sub-services as separate pages if there is search demand for them.
- Internal links between related services and to relevant case studies.

## Proof and E-E-A-T

- Case studies with the client name (where permitted), starting situation, approach and result.
- Team pages with name, role, experience and links to LinkedIn.
- Author attribution on blogs and knowledge articles.
- Real reviews, preferably referring to an external platform (Google, Trustpilot).

## Conversion

- Forms that validate server-side and submit without JS errors. Actually test the form.
- A thank-you page or event for conversion tracking.
- Contact details (phone, email, address) as text, not only in a form.

## Structured data

| Page | Schema | Rich result in Google |
|---|---|---|
| Homepage | `Organization` or `ProfessionalService` (or a more specific LocalBusiness subtype) | Context, local results |
| Service | `Service` with `provider` and `areaServed` | Context |
| Team | `Person` with `worksFor`, `jobTitle`, `sameAs` | Context |
| Case studies and articles | `Article` | Limited |

Use `assets/schema/service.json`.

## Typical mistakes

- A one-pager with anchors (`/#services`) instead of separate pages.
- Generic AI copy without concrete details, client names or numbers.
- Testimonials without a name or source.
- A form that posts client-side to a nonworking endpoint.

## GEO

AI systems answer questions such as "best [service] in [region]" or "which agency for [problem]". Help them with:
- explicit mention of the service area, specializations and industries;
- facts about the company (year founded, team size, clients);
- mentions on external sources (directories, industry associations, press).
