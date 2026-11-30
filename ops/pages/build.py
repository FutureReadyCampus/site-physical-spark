"""Prepare the public static preview under the GitHub Pages project path."""

import re
import sys
from pathlib import Path

site = Path(sys.argv[1])
base = sys.argv[2].rstrip("/")
root_links = re.compile(r"""((?:href|src)=["'])/(?!/)([^"']*)""")
auth_script = re.compile(r"""\n<script src="(?:\.\./)?auth\.js(?:\?[^"]+)?"[^>]*></script>""")


def page_link(match):
    attribute, target = match.groups()
    if target.split("#", 1)[0] == "docs":
        return f"{attribute}https://www.physical-spark.com/{target}"
    return f"{attribute}{base}/{target}"


for page in site.rglob("*.html"):
    html = page.read_text(encoding="utf-8")
    html = root_links.sub(page_link, html)
    page.write_text(auth_script.sub("", html), encoding="utf-8")
