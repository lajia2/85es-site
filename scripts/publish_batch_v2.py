#!/usr/bin/env python3
"""Publish staged 85es.com articles across multiple game directories.

Usage:
  python scripts/publish_batch_v2.py [--dry-run] <slug> [<slug> ...] [hub__games__<game>__dayN ...]

Pipeline (per run):
  1. Read finished drafts from .scratch/pending-publish/<slug>.md
  2. Detect target game from frontmatter `games:` (or GAME_MAP), stamp today's date
     and draft:false, write into content/guides/<game>/<slug>.md
  3. Optional hub snapshots: <hub__games__<game>__dayN>.md -> content/games/<game>.md
  4. Hugo build (--gc --minify) and local verification (HTML + sitemap)
  5. git commit + push (GitHub Data API fallback when the proxy blocks github.com)
  6. IndexNow submit for exactly these URLs (Bing/Yandex, not Google)
  7. Append .scratch/pending-publish/publish-log.md

Staged drafts are gitignored and never enter the Hugo build until this script runs.
"""
import datetime
import os
import re
import subprocess
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
STAGING = os.path.join(ROOT, ".scratch", "pending-publish")
HUGO = os.path.join(os.path.dirname(ROOT), "tools", "hugo.exe")
INDEXNOW = os.path.join(ROOT, "scripts", "indexnow_push.py")
API_PUSH = os.path.join(ROOT, ".scratch", "gh_push_api.py")
PUBLIC_DIR = os.path.join(ROOT, "public")
SITEMAP = os.path.join(PUBLIC_DIR, "sitemap.xml")
LOG = os.path.join(STAGING, "publish-log.md")
BASE = "https://85es.com"

GAME_DIRS = {
    "Drunken Goddess Reflux": "drunken-goddess-reflux",
    "Probably Stolen": "probably-stolen",
    "Abyssal Lapidary": "abyssal-lapidary",
}

GAME_MAP = {
    "streaming-guidelines": "drunken-goddess-reflux",
    "straight-vs-strong": "drunken-goddess-reflux",
    "all-rules": "drunken-goddess-reflux",
    "souls": "drunken-goddess-reflux",
    "player-levels": "drunken-goddess-reflux",
    "music-voice-cast": "drunken-goddess-reflux",
    "strongest-drinks": "drunken-goddess-reflux",
    "patch-notes": "drunken-goddess-reflux",
    "99-achievement": "drunken-goddess-reflux",
    "steam-charts": "drunken-goddess-reflux",
    "endings-no-spoiler": "drunken-goddess-reflux",
    "radioactive-waste": "probably-stolen",
    "dream-dust": "probably-stolen",
    "gem-effects": "abyssal-lapidary",
    "licences": "abyssal-lapidary",
}


def run(cmd, cwd=ROOT, check=True):
    print("$", " ".join(cmd))
    cp = subprocess.run(cmd, cwd=cwd, stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
    out = cp.stdout.decode("utf-8", "ignore")
    if out.strip():
        print(out.strip())
    if check and cp.returncode != 0:
        raise SystemExit("FAILED (exit %d): %s" % (cp.returncode, " ".join(cmd)))
    return cp.returncode, out


def stamp(text, today):
    text, n1 = re.subn(r"(?m)^date:\s*.*$", "date: " + today, text, count=1)
    text, n2 = re.subn(r"(?m)^draft:\s*.*$", "draft: false", text, count=1)
    if n1 != 1 or n2 != 1:
        raise SystemExit("frontmatter date/draft line not found exactly once")
    return text


def detect_game(text, slug):
    m = re.search(r"(?m)^games:\s*\[([^\]]*)\]", text)
    if m:
        for name in re.findall(r'["\']([^"\']+)["\']', m.group(1)):
            if name in GAME_DIRS:
                return GAME_DIRS[name]
    if slug in GAME_MAP:
        return GAME_MAP[slug]
    raise SystemExit("cannot detect target game for slug: " + slug)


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
    tokens = [a.strip() for a in args if a.strip()]
    if not tokens:
        raise SystemExit("usage: publish_batch_v2.py [--dry-run] <slug|hub__...> [...]")

    today = datetime.date.today().isoformat()
    print("== batch publish v2 %s dry_run=%s tokens=%s ==\n" % (today, dry, tokens))

    written = []
    urls = []
    checks = []
    for token in tokens:
        src = os.path.join(STAGING, token + ".md")
        if not os.path.exists(src):
            raise SystemExit("staged draft missing: " + src)
        text = open(src, encoding="utf-8").read()

        if token.startswith("hub__games__"):
            parts = token.split("__")
            game = parts[2]
            if game not in set(GAME_DIRS.values()):
                raise SystemExit("unknown hub game: " + game)
            rel = "content/games/%s.md" % game
            dst = os.path.join(ROOT, rel)
            url = BASE + "/games/%s/" % game
            html = os.path.join(PUBLIC_DIR, "games", game, "index.html")
        else:
            game = detect_game(text, token)
            rel = "content/guides/%s/%s.md" % (game, token)
            dst = os.path.join(ROOT, rel)
            url = BASE + "/guides/%s/%s/" % (game, token)
            html = os.path.join(PUBLIC_DIR, "guides", game, token, "index.html")
            text = stamp(text, today)

        if is_tracked(rel) and os.path.exists(dst) and open(dst, encoding="utf-8").read() == text:
            print("[skip] %s: unchanged and already published" % rel)
        else:
            open(dst, "w", encoding="utf-8").write(text)
            written.append((dst, rel))
            print("[write] %s -> %s" % (token, rel))
        urls.append(url)
        checks.append((token, html, url))

    print("\n-- Hugo build --")
    run([HUGO, "--gc", "--minify"])

    print("\n-- local verification --")
    sitemap = open(SITEMAP, encoding="utf-8").read()
    for token, html, url in checks:
        ok_html = os.path.exists(html)
        ok_map = url in sitemap
        print("  %s: html=%s sitemap=%s" % (token, "OK" if ok_html else "MISSING", "OK" if ok_map else "MISSING"))
        if not (ok_html and ok_map):
            raise SystemExit("local verification failed for " + token)

    if dry:
        for p, rel in written:
            if is_tracked(rel):
                run(["git", "checkout", "--", rel])
            else:
                os.remove(p)
        print("\nDRY RUN OK - staged-in files reverted, no git/IndexNow changes.")
        return

    print("\n-- git commit + push --")
    if written:
        run(["git", "add", "--"] + [rel for _, rel in written])
    else:
        print("  no files written; checking staged diff only")
    diff_code, _ = run(["git", "diff", "--cached", "--quiet"], check=False)
    if diff_code == 0:
        print("  nothing staged; skipping commit/push")
    else:
        msg = "Publish " + today + " batch: " + ", ".join(tokens)
        run(["git", "commit", "-m", msg])
        rc, _ = run(["git", "push", "origin", "main"], check=False)
        if rc == 0:
            print("  pushed via git")
        else:
            print("  git push blocked; using GitHub Git Data API fallback")
            run([sys.executable, API_PUSH])

    print("\n-- IndexNow --")
    run([sys.executable, INDEXNOW] + urls, check=False)

    with open(LOG, "a", encoding="utf-8") as f:
        f.write("\n## %s %s dry_run=%s\n" % (today, datetime.datetime.now().strftime("%H:%M"), dry))
        f.write("tokens: " + ", ".join(tokens) + "\n")
        for u in urls:
            f.write("- " + u + "\n")
    print("\nDONE. URLs:")
    for u in urls:
        print("  " + u)


if __name__ == "__main__":
    main()
