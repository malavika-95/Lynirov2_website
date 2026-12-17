#!/usr/bin/env python3
"""Add Google Analytics 4 (gtag.js) and the Google Tag Manager container to every live HTML page.

GA4 is loaded directly with gtag.js. Do NOT also add a GA4 tag inside GTM for
the same measurement ID, or every page view is counted twice.

Idempotent: pages that already contain the container ID are skipped, so it is
safe to re-run after other pull requests merge or add new pages.
Skips lyniro_v4/ (an old copy of the site that is not in the sitemap) and tools/.

Usage: python3 tools/add-gtm.py   (run from the repository root)
"""
import pathlib
import sys

GTM_ID = "GTM-M9VJDRG2"
GA4_ID = "G-WXQM6PPCZR"

GA4_SNIPPET = f"""<!-- Google tag (gtag.js) -->
<script async src="https://www.googletagmanager.com/gtag/js?id={GA4_ID}"></script>
<script>
  window.dataLayer = window.dataLayer || [];
  function gtag(){{dataLayer.push(arguments);}}
  gtag('js', new Date());
  gtag('config', '{GA4_ID}');
</script>
<!-- End Google tag -->
"""

HEAD_SNIPPET = f"""<!-- Google Tag Manager -->
<script>(function(w,d,s,l,i){{w[l]=w[l]||[];w[l].push({{'gtm.start':
new Date().getTime(),event:'gtm.js'}});var f=d.getElementsByTagName(s)[0],
j=d.createElement(s),dl=l!='dataLayer'?'&l='+l:'';j.async=true;j.src=
'https://www.googletagmanager.com/gtm.js?id='+i+dl;f.parentNode.insertBefore(j,f);
}})(window,document,'script','dataLayer','{GTM_ID}');</script>
<!-- End Google Tag Manager -->
"""

BODY_SNIPPET = f"""<!-- Google Tag Manager (noscript) -->
<noscript><iframe src="https://www.googletagmanager.com/ns.html?id={GTM_ID}"
height="0" width="0" style="display:none;visibility:hidden"></iframe></noscript>
<!-- End Google Tag Manager (noscript) -->
"""

SKIP_DIRS = {"lyniro_v4", "tools", ".git", "node_modules"}


def add_to(path: pathlib.Path) -> str:
    html = path.read_text(encoding="utf-8")
    if GTM_ID in html and GA4_ID in html:
        return "skip"
    lower = html.lower()
    head_at = lower.find("<head")
    if head_at == -1:
        return "no-head"
    head_end = html.find(">", head_at) + 1
    if GA4_ID not in html:
        html = html[:head_end] + "\n" + GA4_SNIPPET + html[head_end:]
    if GTM_ID in html:
        path.write_text(html, encoding="utf-8")
        return "added"
    html = html[:head_end] + "\n" + HEAD_SNIPPET + html[head_end:]
    lower = html.lower()
    body_at = lower.find("<body")
    if body_at == -1:
        return "no-body"
    body_end = html.find(">", body_at) + 1
    html = html[:body_end] + "\n" + BODY_SNIPPET + html[body_end:]
    path.write_text(html, encoding="utf-8")
    return "added"


def main() -> int:
    root = pathlib.Path(".")
    counts = {}
    for page in sorted(root.rglob("*.html")):
        if SKIP_DIRS & set(page.parts):
            continue
        result = add_to(page)
        counts[result] = counts.get(result, 0) + 1
        if result.startswith("no-"):
            print(f"{result}: {page}")
    print(counts)
    return 1 if any(k.startswith("no-") for k in counts) else 0


if __name__ == "__main__":
    sys.exit(main())
