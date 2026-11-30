---
name: "global-authority-stack"
description: "Research-driven off-page authority and entity-building playbook for non-local businesses: e-commerce, SaaS, publishers, B2B, marketplaces, apps and personal brands. Detects the business model, niche, market and money pages from a URL or brief, researches and vets a custom platform directory for that client, then builds the campaign tracker (.xlsx) and the assets. Use for an authority stack, entity stack, link or signal campaign, backlink plan, off-page SEO push or niche directory research for an online business. For a single-location business chasing the Map Pack, use local-authority-stack."
---

# Global Authority Stack Builder (research-driven)

The adaptive sibling of the local authority stack. Where the local playbook fires a fixed list of citation + GBP-signal targets, this one **detects what the business actually is and researches the web to build a directory tailored to its model, niche, market, and money pages.** A SaaS, a Shopify store, and an affiliate blog need completely different signal sources; this skill refuses to treat them the same.

## The 2026 reality this skill is built around
Relevance now beats raw authority. Niche-relevant placements outperform generic submission farms, and link farms / spammy PBNs actively trigger devaluation under Google's link spam policies and core updates (the helpful content system joined core ranking in March 2024). So every target this skill puts in a tracker must pass a relevance + safety bar, volume for its own sake is a liability, not a win. Directory listings and review platforms also increasingly feed AI search (ChatGPT, Perplexity, Google AI), so the goal is presence where both Google AND LLMs look, not just backlinks.

## What this skill produces
1. **A detection profile**: the auto-classified business model, niche, market/language, money pages, and likely competitors. Written into the tracker's `Strategy` sheet.
2. **A custom, researched platform directory**: vetted targets organised by the layers relevant to *this* business model, assembled from live web research (not a canned list).
3. **The campaign tracker (.xlsx)**: scaffolded by `scripts/build_tracker.py` from the config + researched directory, one sheet per directory category, credentials isolated to one sheet.
4. **The assets Claude can produce**: brand/entity content, money-page-targeted pieces, comparison/alternative content, digital-PR angles, profile bios, syndication copy, indexing list.
5. **A manual/tool manifest**: what needs a human, outreach, or an external tool.

## The workflow

### Step 1: Detect the business (read `references/research-methodology.md`)
From a URL (fetch it) or the user's brief, classify:
- **Business model**: e-commerce · SaaS/software · content/affiliate publisher · B2B service/agency · marketplace · mobile app · personal brand/creator. (A site can be a hybrid; pick the primary and note the secondary.)
- **Niche / vertical**: as specific as possible (not "ecommerce" but "outdoor/hiking gear"; not "SaaS" but "B2B email-deliverability tool").
- **Market & language(s)**: global, or specific countries/regions; primary language(s). This decides whether you want US directories, EU/DACH/LatAm/MENA/APAC ones, or multilingual targets.
- **Money pages**: the commercial URLs the campaign must strengthen (category/product pages for ecom; pricing/feature/integration pages for SaaS; pillar/affiliate-review posts for publishers). Off-page equity should funnel toward these, sometimes via an informational intermediary.
- **Competitors**: 2-4 named competitors, for backlink-gap thinking and comparison content.

If a URL is given, fetch it before classifying. Confirm the detected profile with the user in one short summary before heavy research, a wrong niche wastes the whole directory.

### Step 2: Research the custom directory (read `references/business-type-profiles.md` for the category map + query patterns)
For the detected (model × niche × market), search the live web to populate the categories relevant to that model. Use the per-model category maps and search-query templates in the reference. For each candidate platform, apply the vetting rubric in `research-methodology.md` (relevance, authority, real traffic, spam-safety, dofollow/nofollow, language/geo match, cost). Keep the survivors; discard farms.

Aim for depth in the categories that matter for the model (e.g. review platforms + integration directories for SaaS; comparison/aggregator + product-review-blog targets for ecom; syndication + niche-community + guest-post targets for publishers) rather than padding every category equally.

Write the survivors into a directory JSON matching `scripts/directory_schema.json`: a list of categories, each with target rows carrying `site`, `url`, `relevance`, `dofollow`, `cost`, `notes` and `verified_live: true`. The builder refuses any row not marked verified live. Put rejected candidates in `rejected` with the reason, so nobody proposes them again.

### Step 3: Build the tracker
```bash
python3 <this skill's folder>/scripts/build_tracker.py --config client_config.json --directory directory.json \
  --out "<writable folder>/<Brand>_GlobalAuthorityStack.xlsx"
```
The script creates: Strategy (the detection profile, competitors, money pages and branded SERP rows), Address Risk (only when the config has findings), Money Pages, Keywords, an adapted Checklist, one sheet per researched directory category, Rejected, Content Assets, Bios and Boilerplate, Posting Plan, Index Log, and Credentials (isolated, flagged sensitive). No formulas, so no recalc; the script self-verifies sheet integrity.

### Step 4: Generate the assets Claude can produce (read `references/asset-generation.md`)
Produce as separate paste-ready deliverables: brand/entity content, money-page-targeted articles, comparison/"best alternatives" pieces, digital-PR angles, profile bios, syndication copy, image/asset filenames, and (once URLs are filled) the indexing export. Also produce the 30-day post pack and the review request messages described in Entity foundation. Use `local-seo-schema` (in this repo) for any schema/entity JSON-LD.

### Step 5: Hand off the manual manifest
State plainly what needs a human or tool: real outreach/pitches for guest posts and digital PR, paid listings, account creation/logins, app-store or marketplace submissions, and Search Console / IndexNow submissions for owned URLs. Publishing the post pack and sending review requests are client steps: list them with the client as owner. Claude researches, scaffolds, and writes; it does not log into third-party platforms or claim placements are live.

## Entity foundation (runs inside the workflow steps above)

Added Nov 2026 from Jesper Nissen's "7 steps of entity stacking SEO" (YouTube yHNl0PiDce4). One practitioner's method, not Google documentation: use it as supporting signals and never promise a ranking or an AI citation from it. The one-time campaign delivers setup and assets; ongoing posting and chasing reviews are the client's job or a priced monthly add-on.

- **Branded SERP test (Step 1 and report time).** Search the exact brand name and record what ranks on pages 1 and 2. Add a "Branded SERP: baseline / report" row to the `Strategy` sheet. The direction to aim for is a page one made of the brand's own properties. Indexing lags, so report it as a trend, never as a guarantee.
- **Core social set (Step 2), then a bounded post pack (Step 4).** Facebook, Instagram, LinkedIn, Pinterest, TikTok, X and YouTube are the common core, with Threads and Bluesky as extras. Claim and complete them, and require posting on only 2. Step 4 produces a 30-day post pack: 8 posts for each of the client's 2 chosen platforms, wording varied, which the client publishes. Nissen reports that public posts get indexed and can rank for long-tail searches; log post URLs in the `Index Log`.
- **Cross-link (Step 2 onward).** Fill the social fields on every directory and profile that offers them, and mirror the same list in the site's `sameAs` schema.
- **Mine branded SERPs (Step 2).** Search the competitor brand names from Step 1, read the first 2 pages for each (up to 5 on larger scopes), and add the profile and directory platforms that rank to the research candidates. They still pass the vetting rubric before they enter the tracker.
- **Review platforms as validation (Step 2 to choose, Step 4 for messages).** Pick the 1 or 2 review platforms that rank in the niche (Trustpilot for ecom, G2 or Capterra for SaaS, and so on). Step 4 produces review request messages for the client to send. Rules: real customers only; send to every customer, never only the happy ones; no incentives; no pre-written review text; use the platform's own invite flow where it has one. Never write, buy or swap reviews: fake, bought or undisclosed insider reviews breach the US FTC rule (16 CFR Part 465) and the UK DMCC Act. The agency supplies the messages and does not guarantee review counts.

## Operating rules
- **Relevance + safety gate on every target.** If a candidate is a link farm, has no real traffic, or is off-niche, it does not go in the tracker. Note *why* each kept target is relevant.
- **Funnel to money pages.** Every asset's link should support a money page (directly or via an informational page). Track the intended target page per asset.
- **One credentials sheet, never plaintext-per-row.** Logins live only on `Credentials` (flagged sensitive). Warn the user to share it securely.
- **Status honesty.** New rows default to `Pending`; never mark `Live`/`Done` without the user's confirmation. The tracker is proof-of-work.
- **Don't fabricate authority.** No invented DR/DA/traffic numbers. If you didn't verify a metric, write the qualitative reason it's relevant and leave the number for the operator's tool (Ahrefs/SEMrush).
- **Re-research per client.** Do not reuse a previous client's directory wholesale. The detection step exists so each campaign gets its own vetted list. You may reuse evergreen cross-niche platforms, but always re-confirm niche-specific ones.
- **Keep chat output tight.** The deliverables are the tracker and the asset documents. Lead with what was built and where; don't over-format.

## Reference files
- `references/research-methodology.md`: auto-detection procedure and the platform vetting rubric. Read at Step 1.
- `references/business-type-profiles.md`: per-model layer/category maps, current seed platforms (2026), and the search-query templates that drive directory research. Read at Step 2. Has a table of contents.
- `references/asset-generation.md`: templates for each Claude-producible asset, adapted for ecom / SaaS / content. Read at Step 4.
- `scripts/build_tracker.py`: builds the workbook from config + researched directory.
- `scripts/config_schema.json`: client identity, money pages, keywords.
- `scripts/directory_schema.json`: the researched-directory shape the builder consumes.


## Handoffs
- Organization/SoftwareApplication/Product JSON-LD for the money site → **local-seo-schema** (its schema modes are not local-only)
- Single-location Map Pack clients → **local-authority-stack**
- Returning client: if your environment has memory or past chats, recover the prior detection profile and directory before re-researching. Re-confirm niche-specific targets and reuse only what still passes the vetting bar.
