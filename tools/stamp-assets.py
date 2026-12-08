"""Stamp the site's links so browsers load what changed instead of a cached copy. Run from the repo root
after editing any page or anything in assets/:  python3 tools/stamp-assets.py

- assets/site.css, site.js and planner.js get ?v=<short hash of that file>
- links between pages (index.html, parents.html#reserve, ...) get ?v=<short hash of the whole site>, so
  after any change every page link points at the new pages"""
import glob, hashlib, re

PAGES = sorted(glob.glob("*.html"))
ASSETS = ["site.css", "site.js", "planner.js"]
page_link = re.compile(r'href="(%s)(\?v=[0-9a-f]+)?(#[\w-]*)?"' % "|".join(re.escape(p) for p in PAGES))

def unstamped(text):
    return page_link.sub(lambda m: 'href="%s%s"' % (m.group(1), m.group(3) or ""), text)

asset_ver = {f: hashlib.sha256(open("assets/" + f, "rb").read()).hexdigest()[:8] for f in ASSETS}
site = hashlib.sha256()
for page in PAGES:
    site.update(unstamped(open(page).read()).encode())
for f in ASSETS:
    site.update(asset_ver[f].encode())
site_ver = site.hexdigest()[:8]

for page in PAGES:
    s = open(page).read()
    t = unstamped(s)
    for f, v in asset_ver.items():
        t = re.sub(r'(href|src)="assets/%s(\?v=[0-9a-f]+)?"' % re.escape(f), r'\1="assets/%s?v=%s"' % (f, v), t)
    t = page_link.sub(lambda m: 'href="%s?v=%s%s"' % (m.group(1), site_ver, m.group(3) or ""), t)
    if t != s:
        open(page, "w").write(t)
        print("updated", page)
print("site version", site_ver)
