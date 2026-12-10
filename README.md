# claude-authority-stack

![One config in, a full campaign tracker out](assets/hero.png)

**Turn a business's details and keywords into a 17-sheet off-page SEO tracker, ready-to-paste assets, and a to-do list of the steps a person must do.** Works in claude.ai with no terminal, and in Claude Code.

Free and MIT licensed. Built from the playbook Marketing Maniacs runs on client campaigns, cleaned up for public use.

---

## What's inside

| Skill | For | What it does |
|---|---|---|
| [`local-authority-stack`](skills/local-authority-stack/SKILL.md) | Local businesses chasing the Google Map Pack | NAP-consistent citations, per-keyword content, MyMaps, a Google entity stack (G-Stack), indexing, a 30-day post pack and a review request kit, all tracked in one workbook |
| [`global-authority-stack`](skills/global-authority-stack/SKILL.md) | E-commerce, SaaS, publishers, B2B, apps, personal brands | Detects the business model and niche, researches and vets a custom platform list for that client, records what it rejected and why, then builds the tracker |
| [`local-seo-schema`](skills/local-seo-schema/SKILL.md) | Any site | JSON-LD schema, Google Business Profile optimisation, live NAP audits and entity-stacking plans, with 8 starter templates and a validator |

Plus two scripts you can run on their own:
- `build_tracker.py` (one per stack skill): turns a JSON config into the full `.xlsx` tracker and checks its own output.
- `validate_jsonld.py`: fails if your schema doesn't parse or still has a `TODO_` placeholder in it.

## Rules the skills follow

- **Nothing unchecked goes in a tracker.** All 75 platforms in the local list had their homepage load in a real browser on 30 November 2026. That proves the site is up, not that it still accepts free listings, so re-check anything you haven't used in 3 months. The global builder refuses any platform not marked `verified_live`.
- **NAP is never guessed.** The builder stops if the name, address, phone or website is missing. Schema templates use `TODO_` placeholders, never plausible-looking fake data.
- **Every status starts as Pending.** A row becomes Live only when a person has checked it in a browser. The tracker is proof of work.
- **Logins live on one sheet.** The Credentials sheet is the only place for them, flagged as sensitive.
- **Reviews are never manufactured.** The review kit goes to every customer, with no incentives, no suggested text and no gating. Yelp profiles get claimed, but Yelp reviews are never solicited.
- **No invented metrics.** No made-up DR, DA or traffic numbers: the tracker records why a platform fits, and leaves numbers to your SEO tool.
- **Claude writes and organises; people submit.** The skills never log into third-party sites or claim a submission is done.

## Is this gray hat?

No PBNs, no paid links meant to pass ranking, no automated submissions, no fake reviews. Paid directory listings are allowed and marked as costs in the tracker. The G-Stack is a set of Google properties the client owns and links between. Anchor text on self-built properties is the brand name or the bare URL. Cloud stacking is flagged as high risk and off by default. Indexing uses Search Console and IndexNow for owned URLs only, and never tools that push URLs through Google's Indexing API. Most links from profiles and citations are nofollow: the skills count them as entity footprint, not link power.

## Install

### claude.ai (no terminal)
1. Turn on code execution: **Create and edit files** in Settings > Capabilities.
2. Download the three zips from [`dist/`](dist/) or the [latest release](../../releases/latest).
3. In Claude, go to **Customize > Skills**, click **+**, then **+ Create skill** > **Upload a skill**, and upload each zip. If you already have skills with the same names, delete or rename the old ones first.
4. Start a chat: *"Run the local authority stack for this business: [name, address, phone, website, category, keywords]."*

### Claude Code
```bash
git clone https://github.com/MarketingManiac-Farhan/claude-authority-stack.git
mkdir -p ~/.claude/skills
cp -r claude-authority-stack/skills/* ~/.claude/skills/
```

### Just the scripts
```bash
pip install -r requirements.txt
python3 skills/local-authority-stack/scripts/build_tracker.py --config examples/example_config.json --out Example_AuthorityStack.xlsx
python3 skills/global-authority-stack/scripts/build_tracker.py --config examples/example_global_config.json --directory examples/example_directory.json --out Example_Global.xlsx
python3 skills/local-seo-schema/scripts/validate_jsonld.py my-schema.json
```
Tests: `python3 tests/test_builders.py`

## Examples
[`examples/`](examples/) has two fictional clients and the trackers built from them: Harbourline Plumbing Co. (a Halifax plumber, local stack) and Fernwood Tea Co. (an online tea shop, global stack). All names, numbers and addresses there are made up.

## More from the same set

- [claude-design-director](https://github.com/MarketingManiac-Farhan/claude-design-director): website design direction where every choice cites a source, with offline checks for the look of AI-made sites
- [claude-shopify-geo-skills](https://github.com/MarketingManiac-Farhan/claude-shopify-geo-skills): Shopify blog articles AI answer engines can quote
- [claude-seo-content-skills](https://github.com/MarketingManiac-Farhan/claude-seo-content-skills): monthly SEO content strategy, writing and client reports from Search Console data
- [claude-job-kit](https://github.com/MarketingManiac-Farhan/claude-job-kit): job posting triage and an ATS-safe CV checker

## Credits
- The entity-signal rules (core social set, bounded posting, branded SERP mining, reviews as validation) were added after studying Jesper Nissen's ["7 steps of entity stacking SEO"](https://www.youtube.com/watch?v=yHNl0PiDce4) video. They are one practitioner's methods, not Google documentation, and the skills say so. See [NOTICE.md](NOTICE.md).
- The schema skill draws on public entity-SEO work by Casey Keith, Koray Tuğberk Gübür and Andrew Ansley.
- Platform and tool names belong to their owners. This project isn't affiliated with any of them.

## Contributing
Pull requests are welcome, especially verified citation sites for countries beyond the US, UK, Canada and Australia, and platforms that have died (please include the date you checked). Please don't add paid link schemes or anything that submits listings automatically.

## License
[MIT](LICENSE). Built by Farhan Arshad, co-founder of Marketing Maniacs.
