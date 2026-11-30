# Research methodology: detection and vetting

## 1. Detect the business (Step 1)

Fetch the site before classifying. Read the homepage, the main navigation, one product or pricing page, the about page and the footer. Record:

| Field | How to decide | Example |
|---|---|---|
| Business model | What the money changes hands for. Pick a primary and, if hybrid, a secondary | ecommerce (Shopify), secondary publisher |
| Niche | The narrowest honest description of what is sold to whom | loose-leaf tea subscriptions for home brewers |
| Market and language | Currency, shipping countries, hreflang, language of the site, where Search Console traffic comes from if available | US and Canada, English |
| Money pages | Category, product, pricing, feature or pillar pages that earn revenue | /collections/subscriptions |
| Entity anchor | What the entity hangs on: a founder, a product, a place | the founder as tea taster |
| Constraints | Domain age, reviews, budget, regulated niche, address problems | launched this year, few reviews |
| Competitors | 2 to 4 named competitors that rank for the money keywords | |

Then confirm the profile with the user in one short summary. A wrong niche wastes the whole directory.

### Address check (always)
If the only published address is a registered-agent, virtual-office or mail-drop address, do not use it for map listings or as the PostalAddress in schema. Google Business Profile prohibits those addresses (check Bing Places' current guidelines too), and reinstating a suspended profile can take weeks. Record the finding, its source and the action in the config's `address_risk` list; the builder then adds an Address Risk sheet that the operator reads first.

## 2. Vet every candidate platform (Step 2)

A platform enters the tracker only if it passes all of the **gates** and scores well on the **fit** questions.

### Gates (any "no" rejects it)
1. **Live.** The page loads in a real browser today. Record `verified_live: true` and the date.
2. **Real audience.** Real listings, posts or reviews from real businesses or people, updated in the last year.
3. **Not a link scheme.** No paid "permanent dofollow" listings, no sites that exist only to sell links, no private blog networks.
4. **Accepts this client.** The country, language, business type and (for marketplaces) product category are allowed.
5. **Indexed.** A `site:` search for the platform returns profile or listing pages.

### Fit (write the answer as the row's `relevance`)
- Does the niche's audience use it? (Searching "[niche] site:[platform]" returns relevant pages.)
- Does it rank on branded SERPs for the client's competitors? (Entity foundation: mine branded SERPs.)
- Is it a source AI answer engines cite for this kind of question? (Check what ChatGPT, Perplexity or Google AI Overviews cite for 2 or 3 money-keyword questions.)
- Can the client actually maintain it? (A review platform with no reviews hurts more than none.)

### What you never write
- Invented DR, DA or traffic numbers. If you did not see the metric in a tool, write the qualitative reason and leave the number for the operator.
- "Dofollow" without checking a live profile's link with the browser's inspector. Otherwise write `not verified`.

## 3. Record rejections
Every candidate that fails goes into `rejected` with the reason and a category (Link farm, Off-niche, Dead, Geo mismatch, Address risk, Cost vs value). The Rejected sheet stops the same bad idea coming back next month.

## 4. Re-research per client
Evergreen platforms (LinkedIn, Crunchbase, Trustpilot, Medium) can be reused after a fresh live check. Niche platforms must be re-researched for every client.
