#!/usr/bin/env python3
"""Push URLs to IndexNow so Bing/Yandex/Seznam/Naver/Yep discover them fast.

Usage:
  python scripts/indexnow_push.py                 # push every URL in public/sitemap.xml
  python scripts/indexnow_push.py <url> [url...]  # push only the given absolute URLs

The key file must exist at static/<key>.txt (contents = key) and be publicly
reachable at https://85es.com/<key>.txt — IndexNow verifies domain ownership
by fetching that file. Exit code 0 = accepted, non-zero = failed.
"""
import json
import os
import re
import subprocess
import sys
import tempfile
import urllib.request
import urllib.error

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
STATIC = os.path.join(ROOT, "static")
SITEMAP = os.path.join(ROOT, "public", "sitemap.xml")
API = "https://api.indexnow.org/indexnow"
HOST = "85es.com"


def load_key():
    for name in os.listdir(STATIC):
        if name.endswith(".txt") and re.fullmatch(r"[a-f0-9]{32}", name[:-4]):
            key = name[:-4]
            return key, f"https://{HOST}/{key}.txt"
    raise SystemExit("IndexNow key file not found in static/ (expected <32-hex>.txt)")


def urls_from_sitemap():
    if not os.path.exists(SITEMAP):
        raise SystemExit(f"sitemap not found: {SITEMAP} (run hugo build first)")
    xml = open(SITEMAP, encoding="utf-8").read()
    return [u for u in re.findall(r"<loc>(.*?)</loc>", xml) if u.startswith(f"https://{HOST}/")]


def main():
    key, key_location = load_key()
    args = sys.argv[1:]
    urls = args if args else urls_from_sitemap()
    # dedupe, keep order
    seen = set()
    deduped = []
    for u in urls:
        if u not in seen:
            seen.add(u)
            deduped.append(u)
    urls = deduped
    if not urls:
        raise SystemExit("no URLs to submit")

    payload_obj = {
        "host": HOST,
        "key": key,
        "keyLocation": key_location,
        "urlList": urls,
    }
    payload = json.dumps(payload_obj, ensure_ascii=False).encode("utf-8")

    # Prefer curl: this environment has an SSL/proxy issue with Python urllib.
    status, body = None, ""
    tmp = None
    try:
        fd, tmp = tempfile.mkstemp(suffix=".json")
        os.close(fd)
        with open(tmp, "wb") as f:
            f.write(payload)
        cp = subprocess.run(
            ["curl", "--noproxy", "*", "-s", "-w", "\n%{http_code}",
             "--max-time", "30", "-X", "POST", API,
             "-H", "Content-Type: application/json; charset=utf-8",
             "--data-binary", "@" + tmp],
            stdout=subprocess.PIPE, stderr=subprocess.PIPE, timeout=40,
        )
        out = cp.stdout.decode("utf-8", "ignore").strip()
        if "\n" in out:
            body, code = out.rsplit("\n", 1)
            status = int(code) if code.isdigit() else None
    except Exception as e:
        body = f"curl failed: {e}"
    finally:
        if tmp:
            try:
                os.remove(tmp)
            except OSError:
                pass

    # Fallback to urllib if curl produced no usable status.
    if status is None:
        try:
            req = urllib.request.Request(
                API, data=payload,
                headers={"Content-Type": "application/json; charset=utf-8"},
                method="POST",
            )
            with urllib.request.urlopen(req, timeout=30) as r:
                status, body = r.status, r.read().decode("utf-8", "ignore")
        except urllib.error.HTTPError as e:
            status, body = e.code, e.read().decode("utf-8", "ignore")
        except Exception as e:
            raise SystemExit(f"IndexNow request failed: {e} (curl: {body})")

    print(f"IndexNow status={status} urls={len(urls)}")
    if body:
        print("response:", body[:300])
    if status in (200, 202):
        print("OK: IndexNow accepted the submission")
    else:
        raise SystemExit(f"IndexNow rejected submission (status {status})")


if __name__ == "__main__":
    main()
