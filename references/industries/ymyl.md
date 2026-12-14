# YMYL industries

YMYL ("Your Money or Your Life") covers topics that can affect people's health, financial situation, safety or rights: care and health, finance and insurance, legal advice, safety, and information about government and civic matters. Search engines and AI systems set a higher bar for trustworthiness here.

Use this module alongside the site type when the industry is YMYL.

## What gets extra attention

**Who is behind it**
- Full company details: legal name, company registration number, address, regulator or accreditation (for example FSMA registration for financial services in Belgium, a RIZIV number or professional order for healthcare providers, the bar for lawyers).
- Team pages with qualifications.

**Who wrote or checked the content**
- An author with relevant expertise and, where appropriate, a "reviewed by" mention with name and qualification.
- A visible date of the last substantive review.

**Sources**
- References to primary sources (legislation, official bodies, scientific publications).

**Legal and mandatory information**
- Disclaimers where legally required, privacy policy, cookie policy, complaints procedure.
- For financial products: costs, risks and conditions stated clearly and completely. Never shorten this information to make a page more compact.

## Vibe-coded pitfalls in YMYL

- AI-generated copy with general or incorrect claims about health, returns or rights. Flag such claims in the audit and have them checked by a subject-matter expert. Do not rewrite them yourself into new substantive claims.
- Placeholder teams, made-up testimonials or stock photos presented as "our team". Flag this as a priority; it damages trust and can be misleading.
- Missing legal notices because the generator did not include them.

## Structured data

- `Organization` with `identifier` (company registration number), `address`, `sameAs` pointing to official registers where possible.
- `Person` for authors and reviewers with `hasCredential` or `jobTitle`.
- Healthcare: `MedicalOrganization` or a specific subtype (`Dentist`, `Physician`) where appropriate. Only use medical schemas for content if the content was written by professionals.
- `Article` with `author`, and optionally `reviewedBy` on `WebPage`.

## GEO

AI systems are more cautious with YMYL questions and refer more often to authoritative sources. Mentions on official or recognized external sources (professional associations, government sites, quality media) carry more weight here than in other industries.
