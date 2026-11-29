"""The page shell shared by every HTML page: head tags, navigation, footer, and the org icon sprite."""
import functools
import html
import json
import re
from collections.abc import Sequence
from typing import Any

import orgs
from assets import CSS, JS
from config import BASE, MONOGRAM_FONT_SIZES, OG_IMAGE_HEIGHT, OG_IMAGE_WIDTH, REPO, SITE_DESC, SITE_NAME, TOOLS
from context import build_date
from models import LEVELS, NavLink
from seo import meta, page_ld

FOOTER = (f'<footer><p>Created and edited by <a href="https://pablogonzalez.me">Pablo Jesús González Rubio</a> · Content CC BY 4.0 · Code MIT · <a href="{REPO}">Source</a></p>'
          '<ul class="fl"><li><a href="guides.html">Guides</a></li><li><a href="glossary.html">Glossary</a></li><li><a href="faq.html">FAQ</a></li>'
          '<li><a href="drafts.html">Drafts by what they lack</a></li><li><a href="about.html">About</a></li>'
          '<li><a href="privacy.html">Privacy</a></li>'
          f'<li><a href="{REPO}/issues">Contact (GitHub Issues)</a></li><li><a href="llms.txt">llms.txt</a></li><li><a href="llms-full.txt">llms-full.txt</a></li>'
          '<li><a href="sitemap.xml">Sitemap</a></li>'
          f'<li><a href="{REPO}/blob/main/AGENTS.md">AGENTS.md</a></li><li><a href="{REPO}/tree/main/skills/good-code-review">Skill folder</a></li></ul></footer>')


# The body and heading faces are on every page, so load them early. The others load when the page first uses them.
FONT_PRELOAD = "".join(f'<link rel="preload" href="/fonts/{f}.woff2" as="font" type="font/woff2" crossorigin>' for f in ("plex-serif-400", "plex-sans-600"))


def page_url(slug: str) -> str:
    """The URL Cloudflare serves: it redirects /x.html to /x and /index.html to /."""
    return BASE + "/" if slug == "index" else f"{BASE}/{slug}"


def head_tags(title: str, desc: str, slug: str) -> str:
    """Canonical, description, Open Graph, discovery links, and the site-type declaration. The 404 page gets none."""
    if not slug:
        return ""

    def quote(t: str) -> str:
        return html.escape(t, quote=True)

    own = f"og/{slug.replace('/', '--')}.png"  # rendered by tools/og_images.py; the home page and a page not yet rendered use og.png
    image, alt = (f"{BASE}/{own}", title) if (TOOLS / own).exists() else (f"{BASE}/og.png", f"{SITE_NAME}: {SITE_DESC}")
    og = {"title": title, "description": desc, "type": "website", "url": page_url(slug), "site_name": SITE_NAME,
          "image": image, "image:alt": alt, "locale": "en_US", "image:width": str(OG_IMAGE_WIDTH), "image:height": str(OG_IMAGE_HEIGHT)}
    tw = {"card": "summary_large_image", "title": title, "description": desc, "image": image, "image:alt": alt}
    url = page_url(slug)
    return (f'<meta name="description" content="{quote(desc)}"><link rel="canonical" href="{url}">'
            '<meta name="robots" content="index,follow,max-image-preview:large,max-snippet:-1,max-video-preview:-1">'
            '<meta name="theme-color" media="(prefers-color-scheme: light)" content="#fafafa"><meta name="theme-color" media="(prefers-color-scheme: dark)" content="#121212">'
            + "".join(f'<meta property="og:{k}" content="{quote(v)}">' for k, v in og.items())
            + "".join(f'<meta name="twitter:{k}" content="{quote(v)}">' for k, v in tw.items())
            + f'<link rel="alternate" type="text/markdown" href="/{slug}.md"><link rel="alternate" type="text/plain" href="/llms.txt" title="llms.txt">'
            '<link rel="sitemap" type="application/xml" href="/sitemap.xml">'
            '<link rel="ard" href="/.well-known/ard.json">'
            '<link rel="ai-catalog" href="/.well-known/ai-catalog.json"><link rel="alternate" type="application/json" href="/agent.json" title="Agent manifest">'
            '<meta name="is-agentic-site-type" content="content">')


def sprite(body: str) -> str:
    """One hidden SVG with a symbol for each org icon the page uses: the logo, or a monogram badge."""
    def symbol(o: str) -> str:
        if o in orgs.ICONS:
            return f'<symbol id="o-{o}" viewBox="0 0 24 24"><path fill="currentColor" d="{orgs.ICONS[o]}"/></symbol>'
        m = orgs.monogram(o)
        return (f'<symbol id="o-{o}" viewBox="0 0 24 24"><rect x="1" y="1" width="22" height="22" rx="5" fill="none" stroke="currentColor" stroke-width="1.5"/>'
                f'<text x="12" y="12" dy=".35em" text-anchor="middle" fill="currentColor" font-family="sans-serif" font-weight="700" font-size="{MONOGRAM_FONT_SIZES[len(m)]}">'
                f'{html.escape(m)}</text></symbol>')
    used = sorted(set(re.findall(r'<use href="#o-([a-z0-9-]+)"/>', body)))
    return f'<svg class="sprite" aria-hidden="true">{"".join(symbol(o) for o in used)}</svg>' if used else ""


def _nav(links: Sequence[NavLink], cur: str) -> str:
    level_files = {f"{lv}.html" for lv in LEVELS}

    def anchor(link: NavLink) -> str:
        return f'<a href="{link.href}"{" aria-current=page" if link.href == cur else ""}>{html.escape(link.label)}</a>'

    groups = (("Reviews", lambda h: h in level_files), ("Packs", lambda h: h.startswith("pack-")))
    items: list[str] = []
    seen: set[str] = set()
    for link in links:
        for title, test in groups:
            if test(link.href):
                if title not in seen:
                    seen.add(title)
                    menu = "".join(anchor(x) for x in links if test(x.href))
                    key = f"nav-{title.lower()}"
                    items.append(f'<span class="dd"><button type="button" class="nb" popovertarget="{key}" aria-controls="{key}">{title}</button>'
                                 f'<div id="{key}" popover>{menu}</div></span>')
                break
        else:
            items.append(anchor(link))
    items.append(f'<a class="em" href="guides"{" aria-current=page" if cur == "guides.html" else ""}>Guides</a>')
    items.append(f'<a class="em" href="{REPO}/issues/new/choose">Feedback</a>')
    icon = f'<svg viewBox="0 0 24 24" aria-hidden="true"><path d="{orgs.ICONS["github"]}"/></svg>'
    items.append(f'<a class="gh" href="{REPO}" aria-label="GitHub">{icon}<span>GitHub</span></a>')
    return '<header><nav aria-label="Site">' + "".join(items) + "</nav></header>"


def _crumbs(crumbs: Sequence[tuple[str, str]]) -> str:
    """A visible breadcrumb trail; its BreadcrumbList JSON-LD is built by seo.page_ld. The last crumb is the current page and is not a link."""
    if not crumbs:
        return ""
    items = [f'<li><a href="{s}.html">{html.escape(t)}</a></li>' for t, s in crumbs[:-1]] + [f'<li><span aria-current="page">{html.escape(crumbs[-1][0])}</span></li>']
    return (f'<nav class="crumbs" aria-label="Breadcrumb"><ol>{"".join(items)}</ol></nav>')


DIRECTIVE = ('<div class=vh aria-hidden=true>For the complete documentation index, see <a href="/llms.txt" tabindex=-1>llms.txt</a>. '
             'Each page is also served as Markdown at its URL with .md added.</div>')
_LOCAL_HTML_HREF = re.compile(r'href="(/?)([\w/-]+)\.html(?=[?#"])')


def extensionless(markup: str) -> str:
    """Point every internal link at the URL Cloudflare serves, so a link never costs a 301 (`x.html` -> `x`, `index.html` -> `/`)."""
    return _LOCAL_HTML_HREF.sub(lambda m: 'href="/' if m[2] == "index" else f'href="{m[1]}{m[2]}', markup)


def page(title: str, body: str, *, links: Sequence[NavLink] = (), cur: str = "", desc: str = "", slug: str = "",
         ld: dict[str, Any] | None = None, script: bool = False, updated: str = "", stamp_in_footer: bool = False,
         crumbs: Sequence[tuple[str, str]] = ()) -> str:
    """One complete HTML page.

    `script` adds the inline filter script; `slug` turns on the head tags; `ld` is JSON-LD; `updated` shows a date under the heading, or at the top of the footer with `stamp_in_footer`;
    `crumbs` are (label, slug) pairs from Home to this page.
    """
    trail = _crumbs(crumbs)
    stamp = f'<p class="note">Last updated <time datetime="{updated}">{updated}</time></p>' if updated else ""
    footer = FOOTER.replace("<footer>", "<footer>" + stamp, 1) if stamp_in_footer else FOOTER
    if stamp_in_footer:
        stamp = ""
    full, desc = meta(slug, title, desc)
    ld = ld or (page_ld(slug, full, desc, functools.cache(build_date)(), crumbs) if slug else None)
    jsonld = '<script type="application/ld+json">' + json.dumps(ld, ensure_ascii=False).replace("</", "<\\/") + "</script>" if ld else ""
    tail = '<p id=said class=vh role=status></p><script>' + JS + '</script>' if script else ""
    markup = (f'<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="color-scheme" content="light dark">'
            '<meta name="text-scale" content="scale">'
            '<link rel="icon" href="/favicon.svg" type="image/svg+xml"><link rel="icon" href="/favicon.ico" sizes="32x32">'
            f"<title>{html.escape(full)}</title>{head_tags(full, desc, slug)}{FONT_PRELOAD}<style>{CSS}</style></head>"
            f'<body><a class=skip href=#main>Skip to content</a>'
            f"{_nav(links, cur).replace('<header>', '<header>' + DIRECTIVE, 1)}<main id=main tabindex=-1>"
            f'{trail}'
            f"<h1>{html.escape(title)}</h1>{stamp}{body}</main>{sprite(body)}{jsonld}"
            f"{footer}{tail}</body></html>")
    return extensionless(markup)
