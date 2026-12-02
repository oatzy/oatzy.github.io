"""Point dead links on the MySpace month pages at their Wayback snapshot (same rules as apply_wayback.py).

usage: python3 -I _migration/scripts/apply_wayback_myspace.py   (run from the repo root)

Reads _migration/myspace-dead-links.tsv (dead_links.py output). Only href/src targets change; text is kept.
Appends to _migration/link-rewrites.tsv. Re-runnable: replaced URLs no longer match.
"""
import csv, html, re


def replace(text, old, new):
    n = 0
    for o in {old, html.escape(old)}:  # the converter wrote URLs HTML-escaped
        text, k = re.subn(r'((?:href|src)=")' + re.escape(o) + '"', lambda m: m.group(1) + new + '"', text)
        n += k
    return text, n


log, missing = [], []
for r in csv.DictReader(open("_migration/myspace-dead-links.tsv"), delimiter="\t"):
    if not (r["status"].startswith("dead") and r["wayback_url"].startswith("http")):
        continue
    page = r["post"][:7]  # "2007-04-15-myspace" -> 2007-04
    path = f"content/myspace/{page}.md"
    text, n = replace(open(path).read(), r["url"], r["wayback_url"])
    if n:
        open(path, "w").write(text)
        log.append([f"myspace/{page}", "wayback", r["url"], r["wayback_url"]])
    else:
        missing.append(r)

with open("_migration/link-rewrites.tsv", "a") as f:
    csv.writer(f, delimiter="\t", lineterminator="\n").writerows(log)
print(f"rewrote {len(log)} links; {len(missing)} wayback rows not found")
for r in missing:
    print("  not found:", r["post"], r["url"])
