"""Convert the old MySpace blog dump into one Hugo content page per month (format only, wording untouched).

usage: pandoc ~/Old-Blog.odt -t html -o old.html
       python3 -I _migration/scripts/myspace_to_md.py old.html [OUT_DIR]   (run from the repo root)
       OUT_DIR defaults to content/myspace.

Writes content/myspace/YYYY-MM.md (raw HTML; Hugo refuses .html content files by default). Commenters are cut to first name, profile links dropped,
"N years ago" stamps dropped (relative to an unknown dump date), msplinks.com redirects decoded.
Re-runnable, but it overwrites the month pages: don't re-run once they've been hand-edited.
"""
import base64, html, re, sys
from collections import defaultdict
from datetime import datetime
from html.parser import HTMLParser
from pathlib import Path

DATE = re.compile(r"^\d{1,2} [A-Z][a-z]{2} \d{4}$")
TIME = re.compile(r"^\d{1,2}:\d\d [AP]M$")
AGO = re.compile(r"^(about )?\d+ (year|month|week|day|hour|minute)s? ago$")
AUTHOR = "christopher oates"
# MySpace's Like/Comment buttons, and debris from the Greased Lightbox browser add-on that was running when the page was saved
JUNK = re.compile(r"^(Like|·|Comment( \(\d+\))?|Loading image|Click anywhere to cancel|Image unavailable|Greased Lightbox.*|\?\?\+-|\.+|\.\..*%[0-9A-F]{2}.*)$")
NICKNAMES = {"...I defy gravity..."}  # not a real name, so kept whole


class Blocks(HTMLParser):
    """Flatten pandoc's nested lists into a stream of (kind, inner_html, text) blocks: p, h4, and the inline
    text of li items (some posts' bodies sit directly in list items, not in paragraphs)."""

    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.out, self.cap = [], None

    def flush(self):
        kind, parts, text = self.cap
        self.out.append((kind, "".join(parts).strip(), " ".join("".join(text).split())))
        self.cap = None

    def handle_starttag(self, tag, attrs):
        if self.cap is not None and self.cap[0] == "li" and tag in ("p", "h4", "ul", "ol", "li", "div"):
            self.flush()  # li text so far is its own block; the nested block is handled below
        if tag in ("p", "h4", "li") and self.cap is None:
            self.cap = [tag, [], []]
        elif self.cap is not None:
            a = dict(attrs)
            if tag == "img":
                if "/moods/" not in a.get("src", ""):
                    self.cap[1].append(f'<img src="{html.escape(a["src"])}" alt="" loading="lazy">')
            elif tag == "a":
                self.cap[1].append(f'<a href="{html.escape(unredirect(a.get("href", "")))}">')
            elif tag in ("br", "em", "strong", "del"):
                self.cap[1].append(f"<{tag}>")
            # span/anchors and pandoc's styling are dropped

    def handle_endtag(self, tag):
        if self.cap is not None and tag == self.cap[0]:
            self.flush()
        elif self.cap is not None and tag in ("a", "em", "strong", "del"):
            self.cap[1].append(f"</{tag}>")

    def handle_startendtag(self, tag, attrs):
        self.handle_starttag(tag, attrs)

    def handle_data(self, data):
        if self.cap is not None:
            self.cap[1].append(html.escape(data, quote=False))
            self.cap[2].append(data)


def unredirect(url):
    """msplinks.com/<base64 of '01'+url> -> url"""
    m = re.match(r"https?://www\.msplinks\.com/([A-Za-z0-9+/=]+)$", url)
    if m:
        try:
            return base64.b64decode(m.group(1)).decode()[2:]
        except Exception:
            pass
    return url


def tidy(h):
    # strip leading/trailing <br>s and whitespace
    return re.sub(r"^(\s|<br>)+|(\s|<br>)+$", "", h)


def slugify(s):
    return re.sub(r"[^a-z0-9]+", "-", s.lower()).strip("-")[:60].strip("-") or "post"


def parse(blocks):
    posts, p, state = [], None, None
    for kind, inner, text in blocks:
        if kind == "p" and DATE.match(text):
            p = {"date": datetime.strptime(text, "%d %b %Y"), "title": "", "mood": "", "body": [],
                 "time": "", "comments": []}
            posts.append(p)
            state = "head"
        elif p is None:
            continue
        elif kind == "h4" and state == "head":
            p["title"] = text
        elif kind not in ("p", "li") or JUNK.match(text) or (kind == "li" and not inner):
            continue
        elif state in ("head", "body") and text.startswith("Current mood:") and not p["body"]:
            p["mood"] = text[len("Current mood:"):].strip()
            state = "body"
        elif state in ("head", "body") and TIME.match(text):
            p["time"] = text
            state = "after"
        elif state in ("head", "body"):
            state = "body"
            if tidy(inner):
                p["body"].append(tidy(inner))
        elif state == "after":
            if AGO.match(text) or not text:
                continue
            m = re.match(r'<a href="[^"]*">(.*?)</a>\s*(.*)$', inner, re.S)
            if m:  # new comment: <a>Name</a> text
                full = " ".join(html.unescape(re.sub("<[^>]+>", "", m.group(1))).split())
                name = "Oatzy" if full == AUTHOR else full if full in NICKNAMES else (full.split() or ["Anonymous"])[0]
                p["comments"].append({"name": name, "author": full == AUTHOR, "body": [tidy(m.group(2))]})
            elif p["comments"]:
                p["comments"][-1]["body"].append(tidy(inner))
            else:
                print(f"?? stray block after {p['date']:%Y-%m-%d} {p['title']!r}: {text[:60]!r}", file=sys.stderr)
    return posts


def render(p, slug):
    esc = html.escape
    meta = [f'<time datetime="{p["date"]:%Y-%m-%d}">{p["date"]:%-d %b %Y}</time>']
    if p["time"]:
        meta.append(esc(p["time"]))
    if p["mood"]:
        meta.append(f'Current mood: <span class="mood">{esc(p["mood"])}</span>')
    out = [f'<article class="ms-post" id="{slug}">',
           f'<h2><a href="#{slug}">{esc(p["title"])}</a></h2>',
           f'<p class="meta">{" &middot; ".join(meta)}</p>']
    out += [f"<p>{b}</p>" for b in p["body"]]
    if p["comments"]:
        out.append(f'<section class="ms-comments" aria-label="Comments"><h3>Comments ({len(p["comments"])})</h3>')
        for c in p["comments"]:
            body = "".join(f"<p>{b}</p>" for b in c["body"] if b)
            cls = "ms-comment ms-author" if c["author"] else "ms-comment"
            out.append(f'<div class="{cls}"><b>{esc(c["name"])}</b>{body}</div>')
        out.append("</section>")
    out.append("</article>")
    # no blank lines: each article stays one raw-HTML block, so markdown never touches the text
    return re.sub(r"\n\s*\n", "\n", "\n".join(out))


def main():
    blocks = Blocks()
    blocks.feed(Path(sys.argv[1]).read_text())
    posts = parse(blocks.out)
    for p in posts:
        if not p["title"] or not p["time"]:
            print(f"?? missing title/time: {p['date']:%Y-%m-%d} {p['title']!r}", file=sys.stderr)

    months = defaultdict(list)
    for p in posts:
        months[p["date"].strftime("%Y-%m")].append(p)
    out_dir = Path(sys.argv[2] if len(sys.argv) > 2 else "content/myspace")
    out_dir.mkdir(parents=True, exist_ok=True)
    for key, ps in months.items():
        # dump is newest first; show each month oldest first, same-day posts by time
        ps.sort(key=lambda p: (p["date"], datetime.strptime(p["time"] or "12:00 AM", "%I:%M %p").time()))
        seen, parts = set(), []
        for p in ps:
            slug = base = slugify(p["title"])
            n = 2
            while slug in seen:
                slug, n = f"{base}-{n}", n + 1
            seen.add(slug)
            parts.append(render(p, slug))
        first = ps[0]["date"]
        fm = f'---\ntitle: "{first:%B %Y}"\ndate: {first:%Y-%m}-01\nnoindex: true\n---\n'
        (out_dir / f"{key}.md").write_text(fm + "\n\n".join(parts) + "\n")
    print(f"{len(posts)} posts, {sum(len(p['comments']) for p in posts)} comments, {len(months)} months")


if __name__ == "__main__":
    assert JUNK.match("..0%CAI%AB") and JUNK.match("....") and JUNK.match("Comment (3)") and not JUNK.match("..and then")
    main()
