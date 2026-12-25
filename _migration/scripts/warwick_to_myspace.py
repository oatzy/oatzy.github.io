"""Thread a Blogger blog's posts ('Oatzy @ Warwick' = oatzyatuni.blogspot.com, 'Blog Scraps' = myscaps.blogspot.com) into the MySpace month pages, by date and time.

usage: python3 -I _migration/scripts/warwick_to_myspace.py BACKUP_HTML [NAME]   (run from the repo root)

BACKUP_HTML is the BlogBackupr export (2012-01-26); NAME goes on the date line (default 'Oatzy @ Warwick'). Format only, wording untouched: Blogger's tracking pixel,
the 'Powered by ScribeFire' signature and styling-only <span>/<div> wrappers are dropped. The one Blogger image
is expected at static/images/myspace/congrats-splash.jpg. Not re-runnable: it inserts, so a second run duplicates.
"""
import html, re, sys
from datetime import datetime
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from myspace_to_md import slugify, tidy  # same ids and <br> trimming as the MySpace conversion

IMG = "http://4.bp.blogspot.com/_p_IGrzjF6JY/RsQ6t0VGVKI/AAAAAAAAAAU/Oy0CbX2Tyn8/s400/Congrats-Splash.JPG"


def posts(src):
    for title, stamp, body in re.findall(r"<h2>(.*?)</h2>\s*(\d{4}-\d\d-\d\d \d\d:\d\d):\d\d<br/>(.*?)(?=<h2>|\Z)", src, re.S):
        body = re.sub(r'<div class="blogger-post-footer">.*?</div>', "", body, flags=re.S)
        body = re.sub(r'<p class="poweredbyperformancing">.*?</p>', "", body, flags=re.S)
        body = re.sub(r'<a href="[^"]*"><img src="%s"[^>]*/></a>' % re.escape(IMG),
                      '<img src="/images/myspace/congrats-splash.jpg" alt="" loading="lazy"><br>', body)
        body = re.sub(r"</?(span|div)[^>]*>", "", body).replace("<br />", "<br>")
        yield html.unescape(title), datetime.strptime(stamp, "%Y-%m-%d %H:%M"), tidy(body)


def render(title, when, body, slug, name):
    return "\n".join([
        f'<article class="ms-post" id="{slug}">',
        f'<h2><a href="#{slug}">{html.escape(title)}</a></h2>',
        f'<p class="meta"><time datetime="{when:%Y-%m-%d}">{when:%-d %b %Y}</time> &middot; '
        f'{when:%-I:%M %p} &middot; {html.escape(name)}</p>',
        f"<p>{body}</p>",
        "</article>"])


def key(article):
    m = re.search(r'<time datetime="([\d-]+)">[^<]*</time>(?: &middot; (\d+:\d\d [AP]M))?', article)
    return datetime.strptime(f"{m.group(1)} {m.group(2) or '12:00 AM'}", "%Y-%m-%d %I:%M %p")


def main(path, name="Oatzy @ Warwick"):
    n = 0
    for title, when, body in posts(Path(path).read_text()):
        page = Path(f"content/myspace/{when:%Y-%m}.md")
        s = page.read_text()
        ids = set(re.findall(r'<article class="ms-post" id="([^"]+)"', s))
        slug = base = slugify(title)
        i = 2
        while slug in ids:
            slug, i = f"{base}-{i}", i + 1
        new = render(title, when, body, slug, name)
        later = [m.start() for m in re.finditer(r'<article class="ms-post".*?</article>', s, re.S) if key(m.group()) > when]
        if later:
            s = s[:later[0]] + new + "\n\n" + s[later[0]:]
        else:
            s = s.rstrip("\n") + "\n\n" + new + "\n"
        page.write_text(s)
        n += 1
        print(f"{when:%Y-%m-%d %H:%M}  {page.name}  #{slug}")
    print(f"inserted {n} posts")


if __name__ == "__main__":
    assert key('<time datetime="2007-10-01">1 Oct 2007</time> &middot; 9:42 PM') == datetime(2007, 10, 1, 21, 42)
    main(*sys.argv[1:3])
