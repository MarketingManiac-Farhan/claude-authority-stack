#!/usr/bin/env python3
"""build_tracker.py: scaffold the global (non-local) authority stack tracker (.xlsx).

Usage:
  python3 build_tracker.py --config client_config.json --directory directory.json --out Brand_GlobalAuthorityStack.xlsx

The config holds the detection profile (see config_schema.json). The directory holds
the platforms you researched and vetted for THIS client (see directory_schema.json):
there is no canned list, because a SaaS tool, a Shopify store and a publisher need
different sources. Rejected candidates go in the directory too, with the reason,
so nobody proposes them again.

Requirements: Python 3.8+, openpyxl (pip install openpyxl).
MIT License. Part of local-seo-authority-stack.
"""
import argparse, json, re, sys
from datetime import date

try:
    from openpyxl import Workbook, load_workbook
    from openpyxl.styles import Alignment, Font, PatternFill
    from openpyxl.utils import get_column_letter
    from openpyxl.cell.cell import ILLEGAL_CHARACTERS_RE
except ImportError:
    sys.exit("openpyxl not found: pip install openpyxl")

HEAD = Font(bold=True, color="FFFFFF"); FILL = PatternFill("solid", fgColor="17181C")
REQUIRED_CFG = ["brand", "website", "business_model", "niche", "market", "money_pages"]
REQUIRED_ROW = ["site", "url", "relevance", "dofollow", "cost"]
CHECKLIST = [
    "Confirm the detection profile with the client",
    "Branded SERP baseline (brand + competitor names, pages 1 and 2)",
    "Fix entity basics on the money site (Organization schema, sameAs, about page)",
    "Claim and complete the core social set; pick 2 platforms to post on",
    "Work each directory sheet top-down by Priority",
    "Write the content assets (see Content Assets)",
    "Outreach for publications and expert-source pitches",
    "Deliver the 30-day post pack (client publishes)",
    "Deliver review request messages (client sends)",
    "Index every live URL (Search Console / IndexNow)",
    "Branded SERP re-check at report time",
]


def header(ws, cols, widths=None):
    ws.append(cols)
    for c in ws[ws.max_row]:
        c.font = HEAD; c.fill = FILL
    ws.freeze_panes = f"A{ws.max_row + 1}"
    for i, col in enumerate(cols):
        ws.column_dimensions[get_column_letter(i + 1)].width = (widths or {}).get(col, max(14, min(48, len(col) + 8)))


def note(ws, text):
    ws.append([text]); ws[ws.max_row][0].font = Font(italic=True, color="5B5F6B"); ws.append([])


def wrap(ws):
    for row in ws.iter_rows():
        for c in row:
            c.alignment = Alignment(wrap_text=True, vertical="top")


def build(cfg, d, out):
    miss = [k for k in REQUIRED_CFG if not cfg.get(k)]
    if miss: sys.exit(f"config is missing: {miss}")
    for k in ("money_pages", "keywords", "competitors", "existing_entities"):
        if isinstance(cfg.get(k), str): cfg[k] = [cfg[k]]
    for cat in d.get("categories", []):
        if not cat.get("name"): sys.exit("every directory category needs a name")
    for r in d.get("rejected", []):
        if not r.get("site") or not r.get("reason"): sys.exit("every rejected row needs a site and a reason")
    for cat in d.get("categories", []):
        for r in cat.get("targets", []):
            m = [k for k in REQUIRED_ROW if k not in r]
            if m: sys.exit(f"directory row {r.get('site')} in {cat['name']} is missing {m}")
            if r.get("verified_live") is not True:
                sys.exit(f"{r['site']} ({cat['name']}): verified_live must be true. Check it in a browser before it enters a tracker.")

    wb = Workbook(); ws = wb.active; ws.title = "Strategy"
    ws.append([f"{cfg['brand'].upper()}: GLOBAL AUTHORITY STACK"]); ws["A1"].font = Font(bold=True, size=14); ws.append([])
    rows = [("Built", date.today().isoformat()), ("Business model", cfg["business_model"]), ("Niche", cfg["niche"]),
            ("Market / language", cfg["market"]), ("Domain age / constraints", cfg.get("constraints", "")),
            ("Primary differentiator", cfg.get("differentiator", "")), ("Money pages", " · ".join(cfg["money_pages"])),
            ("Entity anchor", cfg.get("entity_anchor", "")), ("Existing entities", " · ".join(cfg.get("existing_entities", []))),
            ("Competitors to watch", " · ".join(cfg.get("competitors", []))),
            ("Branded SERP: baseline", cfg.get("branded_serp_baseline", "")), ("Branded SERP: report", "")]
    for r in rows: ws.append(list(r))
    ws.column_dimensions["A"].width = 28; ws.column_dimensions["B"].width = 100; wrap(ws)

    if cfg.get("address_risk"):
        s = wb.create_sheet("Address Risk")
        s.append(["READ FIRST. The standard playbook can harm this business until the address question is settled."]); s.append([])
        header(s, ["Finding", "Source, verified", "What it means", "Action"])
        for f in cfg["address_risk"]:
            s.append([f.get("finding"), f.get("source"), f.get("meaning"), f.get("action")])
        wrap(s)

    s = wb.create_sheet("Money Pages"); header(s, ["URL", "Role", "Supporting pages", "Notes"])
    for u in cfg["money_pages"]: s.append([u, "", "", ""])

    s = wb.create_sheet("Keywords"); header(s, ["Keyword", "Intent", "Target page", "Notes"])
    for k in cfg.get("keywords", []): s.append([k, "", "", ""])

    s = wb.create_sheet("Checklist"); header(s, ["#", "Task", "Owner", "Status", "Date done"], {"Task": 70})
    for i, t in enumerate(CHECKLIST, 1):
        s.append([i, t, "Client" if "client" in t.lower() and "(client" in t.lower() else "Operator", "Pending", ""])

    cols = ["Platform", "URL", "Why it fits", "Dofollow", "Cost", "Barrier / caveat", "Target page", "Status", "Priority"]
    for n, cat in enumerate(d.get("categories", []), 1):
        s = wb.create_sheet(re.sub(r"[\s-]*-[\s-]*", " - ", re.sub(r"[\[\]:*?/\\]", "-", f"{n} {cat['name']}"))[:31].rstrip(" '-")); header(s, cols, {"Why it fits": 60, "Barrier / caveat": 40})
        for r in cat.get("targets", []):
            s.append([r["site"], r["url"], r["relevance"], r["dofollow"], r["cost"], r.get("notes", ""),
                      r.get("target_page", ""), "Pending", r.get("priority", "")])
        wrap(s)

    s = wb.create_sheet("Rejected")
    s.append(["As valuable as the keeper sheets. Anything proposed again that appears here has already been assessed."]); s.append([])
    header(s, ["Target", "Reason rejected", "Category of rejection"], {"Reason rejected": 70})
    for r in d.get("rejected", []): s.append([r["site"], r["reason"], r.get("category", "")])
    wrap(s)

    s = wb.create_sheet("Content Assets"); header(s, ["Asset", "Type", "Target page it supports", "Status", "Notes"])
    for a in d.get("content_assets", []): s.append([a.get("asset"), a.get("type"), a.get("target"), "Pending", a.get("notes", "")])

    s = wb.create_sheet("Bios and Boilerplate")
    s.append(["PROFILE COPY: use these verbatim and identically everywhere"])
    s.append(["Consistency across profiles is the entity signal. Do not reword per platform."]); s.append([])
    for k, v in (cfg.get("bios") or {}).items(): s.append([k, v])
    s.column_dimensions["A"].width = 26; s.column_dimensions["B"].width = 100; wrap(s)

    s = wb.create_sheet("Posting Plan"); header(s, ["Date", "Platform", "Post text", "Image file", "Target page", "Owner", "Status", "Post URL"])
    note(s, "30-day pack: 8 posts on each of the client's 2 chosen platforms. The client publishes.")

    s = wb.create_sheet("Index Log"); header(s, ["URL", "Source sheet", "Submitted via", "Date submitted", "Indexed? (checked)", "Date checked"])
    note(s, "Fill only when a placement is genuinely live. Never mark Live without confirming it in a browser. This sheet is the proof of work.")

    s = wb.create_sheet("Credentials"); header(s, ["Platform", "Login URL", "Username / email", "Password (or password-manager reference)", "2FA", "Owner"])
    note(s, "SENSITIVE. Logins live only here, never inline on the directory sheets. Do not share this workbook over an unencrypted channel.")

    for sheet in wb.worksheets:  # no formulas, ever
        for row in sheet.iter_rows():
            for c in row:
                if isinstance(c.value, str): c.value = ILLEGAL_CHARACTERS_RE.sub("", c.value)
                if c.data_type == "f": c.data_type = "s"
    wb.save(out)
    wb = load_workbook(out)
    for name in wb.sheetnames:
        hdr = [c.value for c in next(wb[name].iter_rows(max_row=1))] if wb[name].max_row else []
        if "Status" in hdr:
            i = hdr.index("Status")
            if not all(r[i].value in (None, "Pending") for r in wb[name].iter_rows(min_row=2)):
                sys.exit(f"self-check failed: {name}: rows must start Pending")
    return {"sheets": wb.sheetnames, "targets": sum(len(c.get("targets", [])) for c in d.get("categories", [])),
            "rejected": len(d.get("rejected", []))}


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--config", required=True); ap.add_argument("--directory", required=True); ap.add_argument("--out", required=True)
    a = ap.parse_args()
    res = build(json.load(open(a.config, encoding="utf8")), json.load(open(a.directory, encoding="utf8")), a.out)
    print(json.dumps(res, indent=1)); print(f"saved {a.out}")
