# JSON-LD templates

Starter files for Mode A. Every `TODO_` value must be replaced with confirmed data or the property deleted. Never invent NAP, coordinates, hours, prices or sameAs URLs.

- Link entities with `@id` (LocalBusiness to Organization to Person to WebSite).
- FAQPage: only questions and answers that are visible on the page. Google stopped showing FAQ rich results for all sites on 7 May 2026, so use it for entity and AI-answer understanding only.
- Product: no AggregateRating or Review markup unless real reviews are shown on the page.
- Validate: `python3 ../scripts/validate_jsonld.py <file>`, then Google's Rich Results Test and the Schema.org validator.
- Place inside `<script type="application/ld+json">` in the page `<head>`, or through a tag manager.
