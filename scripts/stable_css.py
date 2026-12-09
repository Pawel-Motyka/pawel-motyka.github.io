# Post-render: give Quarto's hashed Bootstrap CSS stable file names.
# Browsers and GitHub Pages cache HTML for up to 10 minutes; with hashed names an
# old cached page asks for a CSS file the new deploy no longer has and renders
# unstyled. Stable names (plus a ?v= hash to bust the CSS cache) avoid that.
import glob, os, re, shutil
site = "_site"
libs = os.path.join(site, "site_libs", "bootstrap")
mapping = {}
for f in glob.glob(os.path.join(libs, "bootstrap*-*.min.css")):
    name = os.path.basename(f)
    m = re.match(r"(bootstrap(?:-dark)?)-([0-9a-f]{8,})\.min\.css$", name)
    if not m:
        continue
    stable = f"{m.group(1)}.min.css"
    shutil.copyfile(f, os.path.join(libs, stable))
    mapping[name] = f"{stable}?v={m.group(2)[:10]}"
for html in glob.glob(os.path.join(site, "**", "*.html"), recursive=True):
    with open(html, encoding="utf-8") as fh:
        s = fh.read()
    t = s
    for old, new in mapping.items():
        t = t.replace(old, new)
    if t != s:
        with open(html, "w", encoding="utf-8") as fh:
            fh.write(t)
print("stable css:", mapping)
