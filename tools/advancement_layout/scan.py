"""Collect the pack's advancements (vanilla + mod jars + enabled integrated packs + datapack) and build the trees
shown on the advancement screen: only advancements with a "display" are drawn, grouped under their root.
Later sources override earlier ones (datapack last); NeoForge load conditions are evaluated where possible
(mod_loaded, false/true, not, and, or; anything else counts as true).
Usage: python -I scan.py <instance_dir> <out.json>"""
import json, os, re, sys, zipfile, glob

inst, out = sys.argv[1], sys.argv[2]
cf = os.path.abspath(os.path.join(inst, "..", ".."))
VANILLA = os.path.join(cf, "Install", "versions", "1.21.1", "1.21.1.jar")
# Integrated packs that are off in this pack (same list as tools/emi_mobs/data.py).
SKIP_PACKS = {"insanesurvivaloverhaul": {"echo_pillar", "farmable_iron", "nether_tweaks"},
              "progressivebosses": {"endergetic_integration"},
              "insanelib": None}
PATH_RE = re.compile(r"^(?:integrated_packs/([^/]+)/)?data/([^/]+)/advancements?/(.+)\.json$")
MODID_RE = re.compile(r'^\s*modId\s*=\s*"([^"]+)"', re.M)

files = {}  # id -> (label, data), last wins
mods = {"minecraft", "neoforge"}

def add(label, ns, path, raw):
    try:
        data = json.loads(raw)
    except Exception:
        return
    files[f"{ns}:{path}"] = (label, data)

def scan_zip(p, label):
    try:
        z = zipfile.ZipFile(p)
    except Exception:
        return
    names = z.namelist()
    if "META-INF/neoforge.mods.toml" in names:
        mods.update(MODID_RE.findall(z.read("META-INF/neoforge.mods.toml").decode("utf-8", "replace")))
    for n in names:
        if n.startswith("META-INF/jarjar/") and n.endswith(".jar"):
            pass
        m = PATH_RE.match(n)
        if not m:
            continue
        pack = m.group(1)
        if pack:
            skip = next((v for k, v in SKIP_PACKS.items() if label.lower().startswith(k)), "none")
            if skip is None or (skip != "none" and pack in skip):
                continue
        add(label + (f"[{pack}]" if pack else ""), m.group(2), m.group(3), z.read(n).decode("utf-8", "replace"))

scan_zip(VANILLA, "minecraft")
for j in sorted(glob.glob(os.path.join(inst, "mods", "*.jar"))):
    scan_zip(j, os.path.basename(j))
dp = os.path.join(inst, "datapacks", "survivalreimagined")
for root, _, fs in os.walk(dp):
    for f in fs:
        rel = os.path.relpath(os.path.join(root, f), dp).replace("\\", "/")
        m = PATH_RE.match(rel)
        if m:
            add("datapack", m.group(2), m.group(3), open(os.path.join(root, f), encoding="utf-8").read())

def cond_ok(c):
    t = c.get("type", "")
    if t == "neoforge:false":
        return False
    if t == "neoforge:true":
        return True
    if t == "neoforge:mod_loaded":
        return c.get("modid") in mods
    if t == "neoforge:not":
        return not cond_ok(c["value"])
    if t == "neoforge:and":
        return all(cond_ok(x) for x in c["values"])
    if t == "neoforge:or":
        return any(cond_ok(x) for x in c["values"])
    return True

adv = {}
for aid, (label, data) in files.items():
    if not isinstance(data, dict) or not all(cond_ok(c) for c in data.get("neoforge:conditions", [])):
        continue
    if "display" not in data:
        continue
    d = data["display"]
    icon = d.get("icon", {})
    adv[aid] = {"parent": data.get("parent"), "source": label, "hidden": d.get("hidden", False),
                "frame": d.get("frame", "task"),
                "title": d.get("title"), "icon": icon.get("id") or icon.get("item")}

# Vanilla only lays out a child under a parent that is drawn too: a display advancement whose parent is missing or
# has no display becomes a root of its own tab.
roots = {}
def root_of(aid, seen=()):
    p = adv[aid]["parent"]
    if not p or p not in adv or aid in seen:
        return aid
    return root_of(p, seen + (aid,))
for aid in adv:
    roots.setdefault(root_of(aid), []).append(aid)
json.dump({"advancements": adv, "tabs": {r: sorted(v) for r, v in roots.items()}}, open(out, "w", encoding="utf-8"), indent=1)
for r, v in sorted(roots.items(), key=lambda kv: -len(kv[1])):
    print(f"{len(v):4d}  {r}  ({adv[r]['source']})")
