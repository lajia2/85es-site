#!/usr/bin/env python3
"""Pull Bing Webmaster Tools data via the JSON REST API (multi-site).

Credential: .scratch/bing_api_key.txt (local only, gitignored). Never commit it.
API key is account-wide and can submit URLs — regenerate in Bing Settings if leaked.

Usage:
  python scripts/bing_webmaster.py                    # pull every site in SITES
  python scripts/bing_webmaster.py 85es.com       # pull one site
  python scripts/bing_webmaster.py --raw              # also print raw JSON

To add a site, add its exact verified URL (with scheme + trailing slash) to SITES.
The site must be verified under the same Bing account as the API key.
"""
import json
import os
import re
import subprocess
import sys
from datetime import datetime, timezone

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SCRATCH = os.path.join(ROOT, ".scratch")
KEY_FILE = os.path.join(SCRATCH, "bing_api_key.txt")
OUT_DIR = os.path.join(SCRATCH, "bing_data")
API = "https://ssl.bing.com/webmaster/api.svc/json"

# Exact verified URLs as shown in Bing Webmaster Tools (scheme + trailing slash).
SITES = [
    "https://85es.com/",
]

ENDPOINTS = [
    "GetFeeds",
    "GetRankAndTrafficStats",
    "GetCrawlStats",
    "GetQueryStats",
    "GetPageStats",
    "GetUrlSubmissionQuota",
]


def load_key():
    if not os.path.exists(KEY_FILE):
        raise SystemExit(f"Bing API key not found: {KEY_FILE}")
    key = open(KEY_FILE, encoding="utf-8").read().strip()
    if not key:
        raise SystemExit("Bing API key file is empty")
    return key


def clean(obj):
    """Strip Bing's __type fields and convert /Date(ms)/ to ISO dates."""
    if isinstance(obj, dict):
        return {k: clean(v) for k, v in obj.items() if k != "__type"}
    if isinstance(obj, list):
        return [clean(v) for v in obj]
    if isinstance(obj, str):
        m = re.fullmatch(r"/Date\((\-?\d+)([+-]\d{4})?\)/", obj)
        if m:
            ms = int(m.group(1))
            if ms <= 0:
                return None
            return datetime.fromtimestamp(ms / 1000, tz=timezone.utc).strftime("%Y-%m-%d %H:%M UTC")
    return obj


def call(method, key, site):
    url = f"{API}/{method}"
    cp = subprocess.run(
        ["curl", "--noproxy", "*", "-s", "--max-time", "40", "-G", url,
         "--data-urlencode", f"apikey={key}",
         "--data-urlencode", f"siteUrl={site}",
         "-H", "Accept: application/json",
         "-w", "\n%{http_code}"],
        stdout=subprocess.PIPE, stderr=subprocess.PIPE, timeout=50,
    )
    out = cp.stdout.decode("utf-8", "ignore").strip()
    if "\n" not in out:
        raise RuntimeError(f"{method}: no response ({cp.stderr.decode('utf-8','ignore')[:100]})")
    body, code = out.rsplit("\n", 1)
    if code != "200":
        raise RuntimeError(f"{method}: HTTP {code} — {body[:200]}")
    return clean(json.loads(body).get("d"))


def fmt_rows(rows, limit=8):
    if not rows:
        return "  (暂无数据 — 该维度尚未积累数据)"
    if not isinstance(rows, list):
        rows = [rows]
    lines = []
    for r in rows[:limit]:
        if isinstance(r, dict):
            lines.append("  " + " | ".join(f"{k}={v}" for k, v in r.items() if v is not None))
        else:
            lines.append(f"  {r}")
    if len(rows) > limit:
        lines.append(f"  ...共 {len(rows)} 条")
    return "\n".join(lines)


def site_slug(site):
    return re.sub(r"[^a-z0-9]+", "-", site.lower()).strip("-")


def pull_site(key, site, raw):
    results = {}
    report = [f"# Bing Webmaster 数据快照 — {site}",
              f"生成时间：{datetime.now().strftime('%Y-%m-%d %H:%M')}", ""]
    for ep in ENDPOINTS:
        try:
            data = call(ep, key, site)
        except Exception as e:
            data = {"error": str(e)}
        results[ep] = data
        report.append(f"## {ep}")
        if isinstance(data, dict) and "error" in data:
            report.append(f"  ERROR: {data['error']}")
        else:
            report.append(fmt_rows(data))
        report.append("")

    stamp = datetime.now().strftime("%Y%m%d_%H%M")
    slug = site_slug(site)
    json_path = os.path.join(OUT_DIR, f"bing_{slug}_{stamp}.json")
    md_path = os.path.join(OUT_DIR, f"bing_{slug}_{stamp}.md")
    with open(json_path, "w", encoding="utf-8") as f:
        json.dump(results, f, ensure_ascii=False, indent=2)
    with open(md_path, "w", encoding="utf-8") as f:
        f.write("\n".join(report))
    return results, report, json_path, md_path


def main():
    key = load_key()
    os.makedirs(OUT_DIR, exist_ok=True)
    raw = "--raw" in sys.argv
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    sites = [s for s in SITES if not args or any(a in s for a in args)]
    if not sites:
        raise SystemExit(f"no matching site. Available: {SITES}")

    all_reports = []
    for site in sites:
        results, report, json_path, md_path = pull_site(key, site, raw)
        all_reports.extend(report)
        all_reports.append("")
        print("\n".join(report))
        print(f"\nSaved: {json_path}")
        print(f"Saved: {md_path}")
        if raw:
            print("\nRAW JSON:")
            print(json.dumps(results, ensure_ascii=False, indent=2))
        print("\n" + "=" * 60 + "\n")

    summary_path = os.path.join(OUT_DIR, "latest.md")
    with open(summary_path, "w", encoding="utf-8") as f:
        f.write("\n".join(all_reports))
    print(f"Combined report: {summary_path}")


if __name__ == "__main__":
    main()
