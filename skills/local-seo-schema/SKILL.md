---
name: local-seo-schema
description: Local SEO strategy, Google Business Profile optimization, structured data / schema markup implementation, entity stacking, and NAP audit workflows. Use this skill for any task involving schema markup, JSON-LD, GBP optimization, local ranking strategy, entity stacking, NAP consistency, citation building, or local search audits. Trigger on "schema," "structured data," "JSON-LD," "GBP," "Google Business Profile," "local SEO," "entity stacking plan," "NAP audit," "local ranking," or "map pack." For running a full citation/signal campaign end-to-end use local-authority-stack; this skill handles the strategy, schema code, GBP plans, and audits that feed it.
---

# Local SEO & Schema Markup

Methodologies applied: entity stacking (Casey Keith, Koray Tugberk Gubur, Andrew Ansley), topical authority via cluster content, GBP optimization (categories, service areas, Q&A, posts, photo cadence).

## Step 0: Route the Request

| Mode | Trigger | Deliverable |
|---|---|---|
| **A. Schema generation** | "schema," "JSON-LD," "structured data for X" | Validated `.json`/`.html` snippet file(s) + placement instructions. Start from `templates/` in this skill |
| **B. GBP optimization** | "GBP," "Business Profile," "map pack" | Prioritized GBP action plan against the completeness checklist + posts calendar |
| **C. NAP audit** | "NAP audit," "citation audit," "consistency check" | Live-researched audit table (xlsx) with fix priority |
| **D. Entity stacking plan** | "entity stack," "knowledge graph," "entity SEO" | 4-step stacking plan mapped to the client's current state |
| **E. Full local audit** | "local SEO audit," "why aren't we ranking locally" | Findings ranked against the local ranking factors + Modes A-D as needed |

## The No-Guess Data Rule (applies to every mode)

Schema built on wrong data is worse than no schema. Therefore:
- **Never invent or guess** NAP details, geo coordinates, opening hours, price ranges, or sameAs URLs.
- Gather real data first: fetch the client's site (contact page, footer, existing schema in page source) and their GBP listing if a URL is given; check memory or past conversations if your environment has them.
- Latitude/longitude: only from the client, their GBP, or their existing markup. If unavailable, output `"latitude": "TODO_CONFIRM"` and tell the user how to get it (right-click their pin in Google Maps).
- Anything unconfirmed ships as a clearly marked `TODO` placeholder, never a plausible-looking fake.

## Mode A: Schema Implementation

**Schema selection by business type** (all @types below are valid schema.org types, if using one not on this list, verify it exists on schema.org first):

| Business | Primary | Supporting |
|---|---|---|
| Local service business | LocalBusiness (most specific subtype) | FAQPage, Service, Organization |
| Law firm | LegalService / Attorney | FAQPage, Service, Organization |
| Dental | Dentist | MedicalOrganization, FAQPage |
| Plumber / HVAC / Electrician | Plumber / HVACBusiness / Electrician | LocalBusiness, FAQPage |
| Restaurant | Restaurant | Menu, OpeningHoursSpecification |
| SaaS | SoftwareApplication | FAQPage, Organization, BreadcrumbList |
| E-commerce | Product + Offer | Review, AggregateRating, BreadcrumbList |

**2026 reality check (state this to the user when relevant):** Google stopped showing FAQ rich results for all sites on 7 May 2026 ([Search Engine Land](https://searchengineland.com/google-to-no-longer-support-faq-rich-results-476957)) and removed HowTo rich results in 2023. Mark up only questions visible on the page, for entity and AI-answer parsing, and validate FAQPage with the Schema.org validator. Review/AggregateRating markup must reflect real on-page reviews, self-serving review markup on LocalBusiness is not eligible for review snippets.

**Base LocalBusiness JSON-LD:**
```json
{
  "@context": "https://schema.org",
  "@type": "[BusinessType]",
  "@id": "https://[domain]/#business",
  "name": "[Business Name]",
  "url": "https://[domain]",
  "telephone": "[phone]",
  "image": "[logo/storefront URL]",
  "address": {"@type": "PostalAddress", "streetAddress": "[street]", "addressLocality": "[city]", "addressRegion": "[state]", "postalCode": "[zip]", "addressCountry": "[CC]"},
  "geo": {"@type": "GeoCoordinates", "latitude": "[lat]", "longitude": "[lng]"},
  "openingHoursSpecification": [],
  "sameAs": ["[GBP URL]", "[Facebook]", "[LinkedIn]"],
  "priceRange": "[$$]",
  "areaServed": {"@type": "GeoCircle", "geoMidpoint": {"@type": "GeoCoordinates", "latitude": "[lat]", "longitude": "[lng]"}, "geoRadius": "[meters]"}
}
```
Interlink entities via `@id` references (LocalBusiness ↔ Organization ↔ Person author ↔ WebPage): that's the stacking advantage.

**Mandatory validation before delivery:** run the JSON through a parser in bash (`python3 -c "import json,sys; json.load(open('schema.json'))"`), fix any error, or run `python3 <this skill's folder>/scripts/validate_jsonld.py <file>` (in this skill), then deliver the file and instruct the user to confirm in Google's Rich Results Test + Schema.org validator. Deliver as a file with exact placement instructions (`<script type="application/ld+json">` in `<head>` or via GTM).

## Mode B: GBP Optimization

Completeness checklist: exact registered business name (no keyword stuffing) • most-specific primary category + up to 9 secondary • address matches website and all citations exactly • SAB → hide address, define service area • local phone over toll-free • website URL to the correct landing page • 750-char description with primary keyword in first sentence • complete hours incl. holidays • services/products fully populated • photos: exterior, interior, team, products (min 10, then 1-2/week) • common customer questions answered on the website (FAQ page and service pages) and reflected in the description and services, because Google discontinued Business Profile Q&A in December 2025 and its AI "Ask Maps" feature now answers from profile data, reviews and the website.

Posts: Offers (set an end date) / Updates / Events (date and time). Minimum 1 a week; vary the wording, name the service and area where natural, and use the post's CTA button. When asked, generate the actual post copy as a 4-week calendar.

Category quick-picks, Lawyers: "Law firm" + practice-area attorney categories | Dental: "Dentist" + "Cosmetic dentist"/"Emergency dental service" | Plumber: "Plumber" + "Drainage service"/"Water heater installation service" | HVAC: "HVAC contractor" + "Air conditioning repair service"/"Heating contractor". For other niches, web search current GBP category lists, categories change; don't rely on memory.

## Mode C: NAP Audit (Claude runs this live)

1. Get canonical NAP from the client (or their site footer/contact page via fetch).
2. Live sweep with web search: search `"[business name]" [city]`, `"[phone]"`, and `"[street address]"`: then fetch the found listings (GBP, Yelp, Facebook, BBB, Apple Maps, Foursquare, industry directories) and record the NAP shown on each.
3. Build the audit table (spreadsheet): Platform | Listed Name | Listed Address | Listed Phone | Match ✓/✗ | Issue | Fix Priority. Flag abbreviations mismatches, old addresses, wrong phone formats, duplicate listings.
4. Prioritize: Tier 1 (GBP, Apple Maps, Bing Places, Yelp, Facebook) → Tier 2 (industry: Avvo/Healthgrades/Angi) → Tier 3 (chamber, city directories).
5. Note honestly which platforms couldn't be verified from search, recommend BrightLocal/Whitespark for the long tail; never claim a listing is clean without seeing it.

## Mode D: Entity Stacking Plan

1. **Core entity**: NAP 100% consistent everywhere; GBP primary category matches schema @type; defined service geography.
2. **Entity properties**: optimized GBP; site Organization + LocalBusiness schema with @id; social profiles with consistent NAP; core platforms (Yelp, BBB, Apple Maps) and data aggregators (Data Axle, Foursquare).
3. **Content reinforcement**: cluster articles referencing the exact entity name; internal links with entity-name anchors; named author with About page + Person schema; FAQ schema answering entity-specific questions. 
4. **Citations**: Tier 1 → 2 → 3 as in Mode C. For full campaign execution (trackers, MyMaps, stacked assets) → **local-authority-stack** skill.

## Local Ranking Factors (diagnosis order for Mode E)
1. GBP relevance (category, description, services vs intent) → 2. Proximity → 3. GBP prominence (reviews, links, citations, engagement) → 4. On-page local signals (NAP, city+service keywords, LocalBusiness schema) → 5. Local/industry backlinks → 6. Behavioral (Maps CTR, calls, directions; unconfirmed: Google itself names relevance, distance and prominence).

## Templates
`templates/` holds starter JSON-LD files with `TODO_` placeholders for every value that must come from the client: LocalBusiness, Organization, Person (author), Service, WebSite, BreadcrumbList, FAQPage and Product. Replace every `TODO_` value with confirmed data or delete the property. `scripts/validate_jsonld.py` fails if any `TODO_` is left or the JSON does not parse.

## Handoffs
- Full citation/signal campaign with trackers → **local-authority-stack** (in this repo); non-local businesses → **global-authority-stack**
