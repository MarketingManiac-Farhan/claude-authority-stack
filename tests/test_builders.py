"""Tests for both tracker builders and the JSON-LD validator. Run from the repo root:
python3 tests/test_builders.py
"""
import json, os, subprocess, sys, tempfile
from openpyxl import load_workbook

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
LOCAL = os.path.join(ROOT, "skills/local-authority-stack/scripts/build_tracker.py")
GLOBAL = os.path.join(ROOT, "skills/global-authority-stack/scripts/build_tracker.py")
VALID = os.path.join(ROOT, "skills/local-seo-schema/scripts/validate_jsonld.py")
EX = os.path.join(ROOT, "examples")
tmp = tempfile.mkdtemp()


def run(*a):
    return subprocess.run([sys.executable, *a], capture_output=True, text=True)


def test_local_builds_and_starts_pending():
    out = os.path.join(tmp, "local.xlsx")
    r = run(LOCAL, "--config", os.path.join(EX, "example_config.json"), "--out", out)
    assert r.returncode == 0, r.stderr
    wb = load_workbook(out)
    assert "Credentials" in wb.sheetnames and wb.sheetnames[0] == "Business Info"
    cit = [row for row in wb["Citations"].iter_rows(min_row=2, values_only=True) if row[1]]
    assert any(r[0] == "Canada" for r in cit), "country list missing for a CA client"
    assert not any(r[0] == "United States" for r in cit), "US list added to a CA client"
    assert wb["MyMaps"].max_row == 1 + len(json.load(open(os.path.join(EX, "example_config.json")))["keywords"])


def test_local_refuses_missing_nap():
    cfg = json.load(open(os.path.join(EX, "example_config.json"))); del cfg["phone"]
    p = os.path.join(tmp, "bad.json"); json.dump(cfg, open(p, "w"))
    r = run(LOCAL, "--config", p, "--out", os.path.join(tmp, "x.xlsx"))
    assert r.returncode != 0 and "never guessed" in (r.stderr + r.stdout)


def test_platform_list_has_urls_and_date():
    data = json.load(open(os.path.join(ROOT, "skills/local-authority-stack/scripts/platforms.json")))
    assert data["verified"]
    for c in data["categories"]:
        for p in c["platforms"]:
            assert p["url"].startswith("https://"), p


def test_global_builds_and_refuses_unverified():
    out = os.path.join(tmp, "global.xlsx")
    r = run(GLOBAL, "--config", os.path.join(EX, "example_global_config.json"), "--directory", os.path.join(EX, "example_directory.json"), "--out", out)
    assert r.returncode == 0, r.stderr
    assert "Rejected" in load_workbook(out).sheetnames
    d = json.load(open(os.path.join(EX, "example_directory.json")))
    d["categories"][0]["targets"][0]["verified_live"] = False
    p = os.path.join(tmp, "dir.json"); json.dump(d, open(p, "w"))
    r = run(GLOBAL, "--config", os.path.join(EX, "example_global_config.json"), "--directory", p, "--out", out)
    assert r.returncode != 0 and "verified_live" in (r.stderr + r.stdout)


def test_validator_rejects_placeholders():
    r = run(VALID, os.path.join(ROOT, "skills/local-seo-schema/templates/organization.json"))
    assert r.returncode == 2 and "placeholder" in r.stdout
    p = os.path.join(tmp, "ok.json"); json.dump({"@context": "https://schema.org", "@type": "Plumber", "name": "Example"}, open(p, "w"))
    assert run(VALID, p).returncode == 0


if __name__ == "__main__":
    for t in [test_local_builds_and_starts_pending, test_local_refuses_missing_nap, test_platform_list_has_urls_and_date,
              test_global_builds_and_refuses_unverified, test_validator_rejects_placeholders]:
        t(); print("ok ", t.__name__)
    print("all tests passed")
