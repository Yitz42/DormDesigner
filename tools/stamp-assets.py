"""Stamp each page's links to assets/site.css, site.js and planner.js with a short hash of the file, so
browsers load the new file after a change instead of a cached copy. Run from the repo root after editing
anything in assets/:  python3 tools/stamp-assets.py"""
import glob, hashlib, re

ver = {f: hashlib.sha256(open("assets/" + f, "rb").read()).hexdigest()[:8] for f in ["site.css", "site.js", "planner.js"]}
for page in sorted(glob.glob("*.html")):
    s = open(page).read()
    t = s
    for f, v in ver.items():
        t = re.sub(r'(href|src)="assets/%s(\?v=[0-9a-f]+)?"' % re.escape(f), r'\1="assets/%s?v=%s"' % (f, v), t)
    if t != s:
        open(page, "w").write(t)
        print("updated", page)
