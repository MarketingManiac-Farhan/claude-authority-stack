---
name: "local-authority-stack"
description: "Runs a full local SEO / Google Business Profile authority-stacking playbook. From a local business's NAP and target keywords it builds the multi-sheet campaign tracker (.xlsx) with verified platform lists, the ordered checklist, every asset Claude can write (brand content, keyword articles, image filenames, NAP block, bios, MyMaps titles, post pack, review kit) and a manual-step manifest. Use for an authority stack, entity stack, GBP push, citation and signal campaign, MyMaps or G-Stack build, or running the playbook for a local business. For e-commerce, SaaS or other online businesses, use global-authority-stack."
---

# Local Authority Stack Builder

An off-page authority engine for local businesses. It pushes a Google Business Profile up the Map Pack and local search by building NAP-consistent citations, topical content per keyword, profile and listing links on real platforms, a Google entity stack, and an indexing pass, all tracked in one workbook.

## What this skill produces

On command, this skill delivers four things:

1. **The campaign tracker**: a multi-sheet `.xlsx` built by `scripts/build_tracker.py` from a client config. Pre-populated with the master platform lists and one row per keyword where relevant.
2. **The campaign checklist / SOP**: the ordered, layered task list (below), so the operator knows exactly what to do and in what order.
3. **Every asset Claude can generate**: brand content, per-keyword articles, optimized image filenames, the citation NAP block, social-profile bios, MyMaps titles, the indexing URL list.
4. **A manual-step manifest**: a clear list of what still needs a human or an external tool (actual submissions, optional cloud-stacking runs, Search Console and IndexNow submissions), so nothing is silently assumed done.

## The campaign architecture (6 layers)

Every campaign is **keyword-count × asset-type**. Know the keyword list and the layers, and the whole campaign is predictable. Run the layers in order, later layers depend on URLs created by earlier ones.

| Layer | Purpose | Assets | Source |
|---|---|---|---|
| **1. Identity & relevance** | Consistent NAP + keyword-rich profile so Google knows who/where/what | Business Info, natural description naming core services and city, category, hours | `Business Info` + `Keywords` sheets |
| **2. Topical content (per keyword)** | Breadth across the topic; contextual links back | PDF/Web 2.0 articles, MyMaps, optimized images, brand content | one set **per keyword** |
| **3. Authority & diversity** | Varied source types pointing back | Citations, social profiles, bio-link aggregators, audio/video | master platform directory |
| **4. Google entity stacking** | Build entity association inside Google's own ecosystem | G-Stack (Drive, Slides, Docs, Sheet, KML, Calendar, Form, Site, Earth, Photos) (all owned by the client and interlinked; cloud stacking is high risk and off by default) | `G-Stack` sheet |
| **5. Indexing** | Help search engines find every live URL | submit owned URLs in Search Console and IndexNow; link third-party URLs from indexed owned pages | `Index Log` sheet |
| **6. Activity & validation** | Keep the entity alive and vouched for by real people | a bounded 30-day post pack on the built profiles and GBP, and a review request kit for real customers | `Posting Plan` + `Reviews` sheets (columns in Entity signals) |

## The master checklist (run in this order)

This is the canonical task order written into the tracker's `Checklist` sheet. Each maps to a layer above.

1. **Facebook Pic Download**: pull existing brand images as raw material.
2. **Optimized Images**: rename to keyword filenames, compress, geotag. (Descriptive filenames help image search. Evidence that EXIF geotags help rankings is weak and mixed, so geotagging is optional.)
3. **Upload Images to Postimages.org**: host optimized images in a public gallery for crawlable, linkable URLs.
4. **Citations**: submit NAP to business directories (master list in references).
5. **Pinterest / Social Media Posts**: pin keyword-named images linking back.
6. **PDF Submission**: submit one keyword-targeted article to each doc-share + Web 2.0 platform.
7. **YouTube**: branded channel + keyword videos.
8. **Audio Submission**: distribute to audio/video platforms.
9. **MyMaps (one per keyword)**: one Google My Map per keyword, each embedding the location. Treat these as entity footprint, not a ranking lever.
10. **Bio Links**: bio-link aggregator profiles pointing to money pages.
11. **Social Profile**: profile pages carrying consistent NAP + a link. Then get the core social URLs into the GBP's own social profile fields (Entity signals, rule 1).
12. **G-Stack**: build the interlinked Google property set.
13. **Cloud stacking (high risk, off by default)**: mass-produced cloud pages can breach Google's scaled content abuse and link spam policies. Only with the client's written, informed agreement, and never as a default step.
14. **Index everything**: submit owned URLs in Search Console and IndexNow, and help third-party URLs get found by linking them from indexed owned pages. Never use tools that push other people's URLs through Google's Indexing API (it only covers job posting and livestream pages). Indexing is never guaranteed.
15. **Post pack** - deliver the 30-day post pack; the client publishes it (Entity signals, rule 3).
16. **Review kit** - deliver the review request kit; the client sends it (Entity signals, rule 6).
17. **Branded SERP re-check** - repeat the Step 1 brand search at report time and show before vs after as a trend.

Items 15 to 17 belong to layer 6. Items 15 and 16 are client-executed, so list them in the Step 5 manual manifest with the client as owner.

## Entity signals: keep the stack alive and vouched for

Added Nov 2026 from Jesper Nissen's "7 steps of entity stacking SEO" (YouTube yHNl0PiDce4), checked against what we already do. Most of his 7 steps (GBP, social profiles, citations, directories, profile links) were already in this playbook. These six rules are the parts we were missing. Evidence level: these are one practitioner's methods and results, not Google documentation. Use them as supporting signals, attribute them to him where a rule says so, and never promise a client a ranking or an AI citation from them.

Scope and ownership for everything below: the one-time campaign delivers assets and setup. Ongoing posting and chasing reviews are not included; they are the client's job or a separately priced monthly add-on. Every account belongs to the client, and every login is handed over in the `Credentials` sheet at the end.

1. **GBP shows the core social set.** At the time of writing, the GBP edit panel has dedicated social profile fields for Facebook, Instagram, LinkedIn, Pinterest, TikTok, X and YouTube. Confirm the fields in the client's live GBP edit panel, then claim and complete a profile for each field shown, and require posting on only 2 of them (rule 3). Owner for entering the URLs in the GBP: whoever has manager access to the GBP; if the agency has none, send the client the exact URLs to paste. Optional extras when budget allows: Threads and Bluesky, then Tumblr, Flickr and Imgur. A brand subreddit only if the client has a Reddit account in good standing; never open a new account to get around a suspension.
2. **Cross-link the entity.** Wherever a citation, directory or profile offers social fields, fill them with the same core social URLs. The website's `sameAs` schema carries the same list (hand off to `local-seo-schema`). This does not change the one-link-per-asset rule: that rule is about contextual links to money pages in the body, and social fields are profile fields.
3. **Use the profiles (bounded).** Nissen calls this the most important step: he reports that public posts on Facebook, X, LinkedIn, Instagram and YouTube get indexed, can rank for long-tail searches, and shows his own posts cited in an AI Overview. He posts daily. Our one-time scope is a 30-day post pack: 8 posts for each of the 2 platforms the client picks, plus 4 weekly GBP posts (20 posts in total). Owner: Claude writes the pack, the client publishes it. After day 30 the client continues, or posting becomes a priced monthly add-on. Write posts about the brand, its services and its areas, but vary the wording and mention them only where natural; a fixed template on every post reads as keyword stuffing. GBP posts reinforce the entity (per Nissen) and help conversion; do not present them as a ranking factor, and never put a phone number in a GBP post. On the 2 social platforms only, one post in the pack may carry the full NAP block, which may add a weak citation signal (his claim). For a service-area business with a hidden address, never post the street address anywhere. Log each published post URL in the `Posting Plan` sheet and the `Index Log`.
4. **Find niche and city directories by research, then verify.** Research "directories for [niche] in [city / province / country]" and add the survivors to the citations list. Default cap: 10 verified additions beyond the master list, unless the scope sold more. Live-check every candidate before it goes in the tracker (loads, accepts the country, free or priced, real listings in the niche). Never put an unverified directory name in the tracker.
5. **Mine branded SERPs for platforms that index.** Search the client's exact brand name and 1 competitor brand name, read the first 2 pages, and list which profile and directory platforms rank. Add the ones the client lacks to the profile batch. Default batch: 10 to 15 profiles built by hand, interlinked, with social fields filled. Larger scopes can go to 3 competitors, 5 pages and 20 to 30 profiles (Nissen's numbers). These are free and they index, but the authority gain is small, so present them as entity footprint, not as link power.
6. **Reviews are the external validation layer.** Nissen's view is that Google uses reviews on GBP and on trusted review platforms to build a picture of a real brand. Treat that as a hypothesis, and as good practice anyway. Pick GBP first, then 1 or 2 third-party platforms that rank for the niche and country (for example HomeStars for Canadian home services, Trustpilot, Facebook recommendations, TripAdvisor for hospitality, G2 or Capterra for software). Claim and complete the Yelp profile but do not ask customers for Yelp reviews, because Yelp's policy forbids soliciting them. The agency supplies the review request kit only: the client sends it, and we never chase customers or guarantee a review count. Rules for the kit: send it to every customer, never only the happy ones (no review gating); no incentives; no pre-written review text; use each platform's own invite flow where it has one (Trustpilot). Never write, buy or swap reviews, and never post one on a client's behalf. Fake, bought or undisclosed insider reviews and review suppression breach the US FTC rule (16 CFR Part 465, in force since October 2024) and the UK DMCC Act (from 6 April 2025): no reviews from staff, family or the agency.

Sheet columns (the builder creates both):
- `Posting Plan`: Date | Platform | Post text | Image file | Target page | Owner | Status | Post URL
- `Reviews`: Platform | Profile URL | Review link | Kit delivered (date) | Owner | Notes

## How to run the playbook

### Step 0: Eligibility and NAP gates
**Eligibility (every client).** A Business Profile needs in-person contact with customers during stated hours. No PO boxes, mail drops, registered-agent or virtual-office addresses unless staffed in those hours. A service-area business that customers don't visit hides its address. If the client fails this gate, stop and say so: a suspended profile can take weeks to reinstate.

**NAP gate (established businesses only).**
If the business already has citations in the wild, run a NAP audit FIRST (the `local-seo-schema` skill, Mode C, does this live via web search). Launching a stack on top of inconsistent existing NAP amplifies the inconsistency across dozens of new properties, the campaign then cements the problem it was meant to fix. Fix or document Tier-1 inconsistencies before Layer 1 begins. Brand-new businesses with no footprint skip this gate.

### Step 1: Gather the client config
Collect from the user (or from an uploaded existing sheet / memory). The two non-negotiables are **NAP** and the **keyword list**: everything scales off these.

Minimum: business name, full address, phone, service area, website, business category, hours, business email, and the keyword list.
Helpful: GBP URL + CID, secondary phone, social handles, payment methods, an existing description.

If a field is missing, ask once for the essentials. Set `country` (US, UK, CA or AU) so the builder adds that country's citation list; for nice-to-haves, leave blank in the tracker (the operator fills later). Do not invent NAP data, wrong NAP poisons the whole campaign.

Before Step 2, also do two checks for every client:
- **Existing accounts.** Ask the client for the list of profiles and listings they already created before building anything. Remove those platforms from the new-submission lists, and fix or reuse the existing account instead (the client shares access or makes the edits from our exact instructions). Never open a second account on a platform the client already uses. Use one sign-up email per client; do not reuse an inbox that already runs another client's listings.
- **Branded SERP baseline.** Search the exact brand name and record what ranks on pages 1 and 2 and whether the GBP panel shows. The direction to aim for is a page one made of the client's own properties plus the GBP panel. If the brand name is a generic keyword phrase (for example "Emergency Plumber Halifax"), competitors will share that page, so say so in the baseline and count owned properties instead. Indexing lags by weeks, so report the re-check as a trend and never as a guarantee.

### Step 2: Write the config JSON
Build a config matching `scripts/config_schema.json`. Put the keyword list in `keywords`. Write a keyword-rich, natural business description (weave 5-8 keywords in without stuffing unnaturally).

### Step 3: Build the tracker
```bash
python3 <this skill's folder>/scripts/build_tracker.py --config client_config.json --out "<writable folder>/<BusinessName>_AuthorityStack.xlsx" [--countries US,CA]
```
The script pre-fills platform lists, creates one row per keyword in the keyword-driven sheets, and isolates all credentials into a single `Credentials` sheet. Recalculate is not needed (no formulas), but the script self-verifies sheet integrity.

### Step 4: Generate the assets Claude can produce
Read `references/asset-generation.md` and produce, as separate deliverables the operator can paste/upload:
- **Brand content**: the About/brand page.
- **Per-keyword articles**: short Web 2.0 / PDF pieces, one per keyword, each linking back to the money site once.
- **Optimized images: Claude EXECUTES this step, not just the filename list.** When the user uploads the raw brand images (checklist item 1), process them in the container: rename to `keyword-with-hyphens.jpg` (one per keyword + brand image), compress to JPEG quality ~82, and embed the business's GPS coordinates as EXIF via `piexif` (`pip install piexif`; add `--break-system-packages` only inside a disposable sandbox such as claude.ai's, never on your own machine; build the GPS IFD from the confirmed lat/lng, same no-guess rule as NAP). Deliver the finished geotagged set where the user can download it, ready for Postimages upload. If no raw images are uploaded, deliver the filename list.
- **Citation NAP block**: the exact name / address / phone / category / description / hours to paste identically into every citation.
- **Social-profile bios**: short + long bio variants with consistent NAP and one link.
- **MyMaps titles**: one per keyword, location-anchored.
- **Indexing list**: once URLs are filled in, export every live Public URL for Search Console and IndexNow.
- **30-day post pack** - 20 paste-ready posts built from the per-keyword articles and optimized images: 8 for each of the client's 2 chosen platforms and 4 weekly GBP posts, each with the image filename to attach. Follow Entity signals, rule 3 (varied wording, no phone number in GBP posts).
- **Review request kit** - the GBP review short link (the client copies it from the GBP), a QR code for it, and two short request messages (WhatsApp/SMS and email) for the client to send to every customer after a finished job. The messages ask for an honest review and contain no suggested review text and no incentive.
- **Branded SERP report** - the Step 1 baseline and the report-time re-check, side by side.

### Step 5: Hand off the manual manifest
State plainly which steps need a human or external tool: actual platform submissions/logins, any agreed cloud-stacking runs, and Search Console / IndexNow submissions. (Image optimization + geotagging is now Claude-executed when raw images are uploaded, see Step 4.) Publishing the post pack and sending the review request kit are client steps, and entering social URLs in the GBP is a step for whoever manages the GBP: name each owner in the manifest. Claude scaffolds and generates; it does not log into third-party sites or claim submissions are done.

## Operating rules

- **NAP consistency is sacred.** The same name, address, and phone string goes everywhere, character-for-character. Generate it once (the NAP block) and reuse.
- **One credentials sheet, never plaintext-per-row.** The tracker keeps logins in the `Credentials` sheet only. Asset logs reference the username, not the password. Warn the user that even this sheet is sensitive and should be shared securely (not emailed in the clear).
- **Anchor text: brand or bare URL.** On properties you build, use the brand name or the bare URL as anchor text. Exact-match keyword anchors on self-placed links are what Google's link spam policy targets. Most of these links are nofollow or ugc: count them as entity footprint, not link power.
- **One link per asset, back to money pages.** Over-linking from a single Web 2.0 / bio property looks spammy. One contextual link out per asset.
- **Status honesty.** Never mark a row `Live`/`Done` unless the user confirms it. Default new rows to `Pending`. The tracker is proof-of-work; fake statuses destroy that.
- **Keyword-named everything.** Images, MyMaps, articles, pins: name by target keyword so each asset carries a topical signal.
- **Activity beats volume.** Claimed, complete, cross-linked profiles with 2 of them actively posted on beat a long list of empty ones. Do not sell profile count as the result.
- **Reviews are never manufactured.** Real customers only; see Entity signals, rule 6. If a client asks for written or bought reviews, decline and offer the review request kit.
- **Don't over-format chat output.** The deliverables are the tracker file and the asset documents. Keep conversational replies tight; lead with what was built and where it is.

## Reference files
- `references/platform-directory.md`: the master submission lists for every layer (citations, bio links, social profiles, PDF/Web 2.0, audio, G-Stack components). Read when populating or extending platform lists.
- `references/asset-generation.md`: templates and rules for each Claude-generated asset (brand content, per-keyword articles, NAP block, bios, image filenames, MyMaps titles).
- `scripts/build_tracker.py`: builds the workbook from a config.
- `scripts/config_schema.json`: the config shape.
- `scripts/platforms.json`: the verified platform list the builder reads (keep it in step with `platform-directory.md`).


## Handoffs
- Pre-launch NAP audit + the money site's LocalBusiness/Organization JSON-LD (and the G-Site's entity markup) → **local-seo-schema** (in this repo)
- Non-local/online clients → **global-authority-stack** (in this repo)
- Long-form article voice, brand imagery and monthly reporting: use your own writing, image and reporting tools or skills.
