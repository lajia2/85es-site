#!/usr/bin/env python3
"""Publish a batch of staged 85es.com articles to production.

Usage:
  python scripts/publish_batch.py <slug> [slug...]
  python scripts/publish_batch.py --dry-run <slug> [slug...]

Pipeline (per run):
  1. Read finished drafts from .scratch/pending-publish/<slug>.md
  2. Stamp today's date + draft:false and write into content/guides/probably-stolen/
  3. Hugo build (--gc --minify) and local verification (HTML + sitemap)
  4. git commit + push (Cloudflare Pages auto-rebuilds on push to main)
  5. IndexNow submit for exactly these article URLs (Bing/Yandex, not Google)

Notes:
  - Already-published (git-tracked) slugs are skipped on write and only re-submitted.
  - --dry-run does steps 1-3 then removes the staged-in files; no git/IndexNow.
  - Live-site verification is done by the caller via WebFetch, because this
    environment cannot reach 85es.com over curl (HTTP 000 through the proxy).
"""
import datetime
import os
import re
import subprocess
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
STAGING = os.path.join(ROOT, ".scratch", "pending-publish")
CONTENT_DIR = os.path.join(ROOT, "content", "guides", "probably-stolen")
HUGO = os.path.join(os.path.dirname(ROOT), "tools", "hugo.exe")
INDEXNOW = os.path.join(ROOT, "scripts", "indexnow_push.py")
PUBLIC_DIR = os.path.join(ROOT, "public")
SITEMAP = os.path.join(PUBLIC_DIR, "sitemap.xml")
LOG = os.path.join(STAGING, "publish-log.md")
BASE = "https://85es.com/guides/probably-stolen/"


def run(cmd, cwd=ROOT, check=True):
    print("$", " ".join(cmd))
    cp = subprocess.run(cmd, cwd=cwd, stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
    out = cp.stdout.decode("utf-8", "ignore")
    if out.strip():
        print(out.strip())
    if check and cp.returncode != 0:
        raise SystemExit(f"FAILED (exit {cp.returncode}): {' '.join(cmd)}")
    return cp.returncode, out


def stamp(text, today):
    text, n1 = re.subn(r"(?m)^date:\s*.*$", "date: " + today, text, count=1)
    text, n2 = re.subn(r"(?m)^draft:\s*.*$", "draft: false", text, count=1)
    if n1 != 1 or n2 != 1:
        raise SystemExit("frontmatter date/draft line not found exactly once")
    return text


def is_tracked(rel):
    cp = subprocess.run(["git", "ls-files", "--error-unmatch", rel],
                        cwd=ROOT, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    return cp.returncode == 0


def main():
    args = sys.argv[1:]
    dry = False
    if args and args[0] == "--dry-run":
        dry = True
        args = args[1:]
    slugs = [a.strip() for a in args if a.strip()]
    if not slugs:
        raise SystemExit("usage: publish_batch.py [--dry-run] <slug> [slug...]")

    today = datetime.date.today().isoformat()
    print(f"== batch publish {today} dry_run={dry} slugs={slugs} ==\n")

    written = []
    urls = []
    for slug in slugs:
        src = os.path.join(STAGING, slug + ".md")
        rel = "content/guides/probably-stolen/" + slug + ".md"
        dst = os.path.join(ROOT, "content", "guides", "probably-stolen", slug + ".md")
        if not os.path.exists(src):
            raise SystemExit(f"staged draft missing: {src}")
        if is_tracked(rel):
            print(f"[skip] {slug}: already published (git-tracked); will only re-submit URL")
        else:
            text = open(src, encoding="utf-8").read()
            open(dst, "w", encoding="utf-8").write(stamp(text, today))
            written.append(dst)
            print(f"[write] {slug} -> {rel} (date {today})")
        urls.append(BASE + slug + "/")

    print("\n-- Hugo build --")
    run([HUGO, "--gc", "--minify"])

    print("\n-- local verification --")
    sitemap = open(SITEMAP, encoding="utf-8").read()
    for slug, url in zip(slugs, urls):
        html = os.path.join(PUBLIC_DIR, "guides", "probably-stolen", slug, "index.html")
        ok_html = os.path.exists(html)
        ok_map = url in sitemap
        print(f"  {slug}: html={'OK' if ok_html else 'MISSING'} sitemap={'OK' if ok_map else 'MISSING'}")
        if not (ok_html and ok_map):
            raise SystemExit(f"local verification failed for {slug}")

    if dry:
        for p in written:
            os.remove(p)
        print("\nDRY RUN OK - staged-in files removed, no git/IndexNow changes.")
        return

    print("\n-- git commit + push --")
    run(["git", "add", "--"] + [os.path.relpath(p, ROOT) for p in written])
    diff_code, _ = run(["git", "diff", "--cached", "--quiet"], check=False)
    if diff_code == 0:
        print("  nothing staged (all already published); skipping commit/push")
    else:
        msg = "Publish " + today + " batch: " + ", ".join(slugs)
        run(["git", "commit", "-m", msg])
        run(["git", "push", "origin", "main"])

    print("\n-- IndexNow --")
    run([sys.executable, INDEXNOW] + urls, check=False)

    with open(LOG, "a", encoding="utf-8") as f:
        f.write(f"\n## {today} {datetime.datetime.now().strftime('%H:%M')} dry_run=False\n")
        f.write("slugs: " + ", ".join(slugs) + "\n")
        for u in urls:
            f.write("- " + u + "\n")
    print("\nDONE. URLs:")
    for u in urls:
        print("  " + u)


if __name__ == "__main__":
    main()
