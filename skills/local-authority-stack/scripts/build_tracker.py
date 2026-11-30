#!/usr/bin/env python3
"""build_tracker.py: scaffold the local authority stack campaign tracker (.xlsx).

Usage:
  python3 build_tracker.py --config client_config.json --out Brand_AuthorityStack.xlsx [--countries US,CA]

Reads the client config (see config_schema.json) and the verified platform list
(platforms.json, next to this script), then writes one workbook with every sheet
the playbook needs. No formulas, so nothing to recalculate. Every status starts as
"Pending": a row only becomes "Live" when a person confirms it in a browser.

Requirements: Python 3.8+, openpyxl (pip install openpyxl).
MIT License. Part of local-seo-authority-stack.
"""
import argparse, json, os, re, sys, unicodedata
from datetime import date

try:
    from openpyxl import Workbook, load_workbook
    from openpyxl.styles import Alignment, Font, PatternFill
    from openpyxl.utils import get_column_letter
    from openpyxl.cell.cell import ILLEGAL_CHARACTERS_RE
except ImportError:
    sys.exit("openpyxl not found: pip install openpyxl")

HERE = os.path.dirname(os.path.abspath(__file__))
REQUIRED = ["business_name", "address", "phone", "website", "category", "keywords"]
COUNTRY_SHEETS = {"US": "Citations: United States", "GB": "Citations: United Kingdom", "UK": "Citations: United Kingdom",
                  "CA": "Citations: Canada", "AU": "Citations: Australia"}
CHECKLIST = [
    (1, "Facebook pic download", "Pull existing brand images as raw material", "Operator"),
    (2, "Optimized images", "Rename to keyword filenames, compress, geotag from confirmed coordinates", "Claude"),
    (3, "Upload images to Postimages", "Public gallery for crawlable image URLs", "Operator"),
    (4, "Citations", "Submit the identical NAP block to every directory on the Citations sheet", "Operator"),
    (5, "Pinterest / social posts", "Pin keyword-named images linking back", "Operator"),
    (6, "PDF and Web 2.0", "One keyword article per platform, one link back", "Operator"),
    (7, "YouTube", "Brand channel plus keyword videos", "Operator"),
    (8, "Audio and video", "Distribute to audio and video platforms", "Operator"),
    (9, "MyMaps (one per keyword)", "One Google My Map per keyword embedding the location", "Operator"),
    (10, "Bio links", "Bio-link profiles pointing to money pages", "Operator"),
    (11, "Social profiles", "Consistent NAP plus a link; core social URLs into the GBP social fields", "Operator / GBP manager"),
    (12, "G-Stack", "Interlinked Google property set (see G-Stack sheet)", "Operator"),
    (13, "Cloud stacking (off by default)", "High risk under Google spam policies; only with the client's written, informed agreement", "Operator"),
    (14, "Index everything", "Submit owned URLs in Search Console / IndexNow; link third-party URLs from indexed owned pages", "Operator"),
    (15, "30-day post pack", "Claude writes it; the client publishes it", "Client"),
    (16, "Review request kit", "Claude writes it; the client sends it to every customer", "Client"),
    (17, "Branded SERP re-check", "Repeat the baseline brand search and report the trend", "Claude"),
]
LOG_COLS = ["Platform", "Signup URL", "Public URL", "Username (see Credentials)", "Status", "Date live", "Notes"]
KW_COLS = ["Keyword", "Platform", "Asset title", "Public URL", "Target page", "Status", "Date live", "Notes"]
HEAD = Font(bold=True, color="FFFFFF"); FILL = PatternFill("solid", fgColor="17181C")


def header(ws, cols, widths=None):
    ws.append(cols)
    for c in ws[ws.max_row]:
        c.font = HEAD; c.fill = FILL
    ws.freeze_panes = f"A{ws.max_row + 1}"
    for i, col in enumerate(cols):
        ws.column_dimensions[get_column_letter(i + 1)].width = (widths or {}).get(col, max(14, min(42, len(col) + 6)))


def note(ws, text):
    ws.append([text]); ws[ws.max_row][0].font = Font(italic=True, color="5B5F6B")
    ws.append([])


def build(cfg, out, countries):
    missing = [k for k in REQUIRED if not cfg.get(k)]
    if missing:
        sys.exit(f"config is missing required fields: {missing}. NAP is never guessed: ask the client.")
    kws = cfg["keywords"]
    if not isinstance(kws, list) or not kws or not all(isinstance(k, str) and k.strip() for k in kws):
        sys.exit("keywords must be a list of non-empty strings")
    cfg["keywords"] = [ILLEGAL_CHARACTERS_RE.sub("", k).strip() for k in kws]
    if cfg.get("socials") and not isinstance(cfg["socials"], dict):
        sys.exit('socials must be an object, e.g. {"facebook": "https://..."}')
    bad = [c for c in countries if c not in COUNTRY_SHEETS]
    if bad:
        print(f"WARNING: no country citation list for {bad} (available: US, UK, CA, AU). Research that country's directories (Entity signals rule 4).", file=sys.stderr)
    platforms = json.load(open(os.path.join(HERE, "platforms.json"), encoding="utf8"))
    cats = {c["name"]: c for c in platforms["categories"]}
    kws = cfg["keywords"]
    wb = Workbook(); ws = wb.active; ws.title = "Business Info"

    header(ws, ["Field", "Value"], {"Field": 26, "Value": 70})
    fields = ["business_name", "address", "phone", "secondary_phone", "website", "email", "category", "service_area",
              "hours", "gbp_url", "gbp_cid", "latitude", "longitude", "payment_methods", "description"]
    for f in fields:
        v = cfg.get(f, "")
        ws.append([f.replace("_", " ").title(), ", ".join(v) if isinstance(v, list) else v])
    for f, v in (cfg.get("socials") or {}).items():
        ws.append([f"Social: {f}", v])
    ws.append([]); ws.append(["Tracker built", date.today().isoformat()])
    ws.append(["Platform list verified", platforms["verified"]])
    for r in ws.iter_rows(min_row=2):
        r[1].alignment = Alignment(wrap_text=True, vertical="top")

    s = wb.create_sheet("Keywords"); header(s, ["#", "Keyword", "Target page", "Image filename", "MyMaps title", "Notes"])
    slug = lambda k: re.sub(r"[^a-z0-9]+", "-", unicodedata.normalize("NFKD", k).encode("ascii", "ignore").decode().lower()).strip("-") or "image"
    city = cfg.get("city") or (cfg.get("service_area") or "").split(",")[0].strip()
    for i, k in enumerate(kws, 1):
        s.append([i, k, cfg.get("keyword_targets", {}).get(k, cfg["website"]), f"{slug(k)}.jpg",
                  f"{k.title()} | {cfg['business_name']}" + (f" ({city})" if city and city.lower() not in k.lower() else ""), ""])

    s = wb.create_sheet("Checklist"); header(s, ["#", "Task", "What", "Owner", "Status", "Date done"], {"What": 60, "Task": 32})
    for n, t, w, o in CHECKLIST:
        s.append([n, t, w, o, "Pending", ""])

    s = wb.create_sheet("Citations"); header(s, ["Group"] + LOG_COLS)
    groups = ["Citations: core (all countries)"] + [COUNTRY_SHEETS[c] for c in countries if c in COUNTRY_SHEETS]
    seen = set()
    for g in groups:
        if g in seen: continue
        seen.add(g)
        for p in cats[g]["platforms"]:
            s.append([g.replace("Citations: ", ""), p["name"], p["url"], "", "", "Pending", "", ""])
    note(s, "Add researched niche and city directories below (Entity signals rule 4). Live-check each before adding.")

    for sheet, cat in [("Social Profiles", "Social profiles"), ("Bio Links", "Bio links"), ("Audio and Video", "Audio and video"),
                       ("Review Platforms", "Review platforms")]:
        s = wb.create_sheet(sheet); header(s, LOG_COLS)
        for p in cats[cat]["platforms"]:
            s.append([p["name"], p["url"], "", "", "Pending", "", ""])

    s = wb.create_sheet("PDF and Web 2.0"); header(s, KW_COLS)
    web2 = cats["PDF and Web 2.0"]["platforms"]
    for i, k in enumerate(kws):
        p = web2[i % len(web2)]
        s.append([k, p["name"], f"{k.title()}: {cfg['business_name']}", "", cfg.get("keyword_targets", {}).get(k, cfg["website"]), "Pending", "", ""])
    note(s, "One keyword per platform per row; rotate through the platform list as keywords grow.")

    s = wb.create_sheet("MyMaps"); header(s, KW_COLS)
    for k in kws:
        s.append([k, "Google My Maps", f"{k.title()} | {cfg['business_name']}", "", cfg["website"], "Pending", "", ""])

    s = wb.create_sheet("Images"); header(s, ["Keyword", "Filename", "Geotagged", "Postimages URL", "Pinterest pin URL", "Status"])
    for k in kws:
        s.append([k, f"{slug(k)}.jpg", "No", "", "", "Pending"])

    s = wb.create_sheet("G-Stack"); header(s, ["Component", "Title", "Public URL", "Links to", "Status", "Notes"])
    for comp in ["Drive folder", "Google Docs (one per keyword)", "Google Sheets", "Google Slides", "Google Forms", "Google Drawings",
                 "Google Calendar", "Google My Maps", "Google Sites", "Google Earth project", "Google Photos album", "Blogger", "YouTube"]:
        s.append([comp, f"{cfg['business_name']}: {comp}", "", "GBP + money site", "Pending", ""])

    s = wb.create_sheet("Posting Plan"); header(s, ["Date", "Platform", "Post text", "Image file", "Target page", "Owner", "Status", "Post URL"])
    note(s, "30-day pack: 8 posts on each of the client's 2 chosen platforms plus 4 weekly GBP posts. Client publishes. No phone numbers in GBP posts.")

    s = wb.create_sheet("Reviews"); header(s, ["Platform", "Profile URL", "Review link", "Kit delivered (date)", "Owner", "Notes"])
    s.append(["Google Business Profile", cfg.get("gbp_url", ""), "", "", "Client", "Send to every customer. No gating, no incentives, no pre-written text."])
    note(s, "Claim Yelp, but never ask customers for Yelp reviews: Yelp's policy forbids soliciting them.")

    s = wb.create_sheet("Branded SERP"); header(s, ["Date", "Query", "Page", "Position", "URL", "Owned by client?", "Notes"])
    note(s, "Baseline at Step 1, repeat at report time. Report as a trend, never a guarantee.")

    s = wb.create_sheet("Index Log"); header(s, ["URL", "Source sheet", "Submitted via", "Date submitted", "Indexed? (checked)", "Date checked"])
    note(s, "Fill only when a placement is genuinely live. Never mark Live without checking it in a browser.")

    s = wb.create_sheet("Credentials"); header(s, ["Platform", "Login URL", "Username / email", "Password (or password-manager reference)", "2FA", "Owner"])
    note(s, "SENSITIVE. Logins live only on this sheet. Prefer a password-manager reference to a plaintext password. Never share this workbook over an unencrypted channel.")

    for sheet in wb.worksheets:  # no formulas, ever: text that starts with "=" stays text
        for row in sheet.iter_rows():
            for c in row:
                if isinstance(c.value, str):
                    c.value = ILLEGAL_CHARACTERS_RE.sub("", c.value)
                if c.data_type == "f":
                    c.data_type = "s"
    wb.save(out)
    return verify(out, len(kws), groups)


def verify(out, n_kw, groups):
    wb = load_workbook(out)
    expected = ["Business Info", "Keywords", "Checklist", "Citations", "Social Profiles", "Bio Links", "Audio and Video", "Review Platforms",
                "PDF and Web 2.0", "MyMaps", "Images", "G-Stack", "Posting Plan", "Reviews", "Branded SERP", "Index Log", "Credentials"]
    def need(ok, msg):
        if not ok: sys.exit(f"self-check failed: {msg}")
    need(wb.sheetnames == expected, f"sheet mismatch: {wb.sheetnames}")
    need(wb["Keywords"].max_row == n_kw + 1, "one Keywords row per keyword")
    need(wb["MyMaps"].max_row == n_kw + 1, "one MyMaps row per keyword")
    need(wb["Checklist"].max_row == len(CHECKLIST) + 1, "checklist rows")
    for name in wb.sheetnames:
        ws = wb[name]
        hdr = [c.value for c in ws[1]]
        if "Status" in hdr:
            i = hdr.index("Status")
            need(all(r[i].value in (None, "Pending") for r in ws.iter_rows(min_row=2)), f"{name}: new rows must start as Pending")
        need(name == "Credentials" or not any("password" in str(h).lower() for h in hdr), f"{name}: password column outside Credentials")
    return {"sheets": len(expected), "keywords": n_kw, "citation_groups": groups}


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--config", required=True); ap.add_argument("--out", required=True)
    ap.add_argument("--countries", default="", help="comma list: US, UK, CA, AU (defaults to config 'country')")
    a = ap.parse_args()
    cfg = json.load(open(a.config, encoding="utf8"))
    countries = [c.strip().upper() for c in (a.countries or cfg.get("country", "")).split(",") if c.strip()]
    print(json.dumps(build(cfg, a.out, countries), indent=1))
    print(f"saved {a.out}")
