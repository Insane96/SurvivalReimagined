"""Collect the pack's advancements (vanilla + mod jars + enabled integrated packs + datapack) and build the trees
shown on the advancement screen: only advancements with a "display" are drawn, grouped under their root.
Later sources override earlier ones (datapack last); NeoForge load conditions are evaluated where possible
(mod_loaded, false/true, not, and, or, Quark's zeta:flag and Supplementaries' supplementaries:flag; anything else
counts as true, and unknown flags are listed on stderr).
zeta:flag is either a module's flag (its name in lowercase, e.g. hollow_logs for "Hollow Logs") or an option's
(@Config(flag = ...) on a module field): both are read from the annotations in the Quark jars' classes and looked up
in config/quark-common.toml. An option flag is on only if its module (and the module's category) is on too.
supplementaries:flag is looked up in config/supplementaries-common.toml as a table with that name (its "enabled") or
a boolean key with that name.
insanelib:feature_enabled is looked up in ISO's configs.
Filters in the mod jars' pack.mcmeta files ("filter": {"block": [...]}, e.g. Incendium Biomes Only hiding Incendium's
advancements) remove the matching advancements of the other jars.
Usage: python -I scan.py <instance_dir> <out.json>"""
import json, os, re, sys, zipfile, glob, struct, tomllib

inst, out = sys.argv[1], sys.argv[2]
# CurseForge's Install folder is two levels above the instance, more from a git worktree inside it
cf = os.path.abspath(inst)
while not os.path.isfile(VANILLA := os.path.join(cf, "Install", "versions", "1.21.1", "1.21.1.jar")):
    if os.path.dirname(cf) == cf:
        sys.exit("Minecraft 1.21.1's jar not found")
    cf = os.path.dirname(cf)
# Integrated packs that are off in this pack (same list as tools/emi_mobs/data.py).
SKIP_PACKS = {"insanesurvivaloverhaul": {"echo_pillar", "farmable_iron", "nether_tweaks"},
              "progressivebosses": {"endergetic_integration"},
              "insanelib": None}
# Integrated packs added above the others of their mod (addServerPack with a priority): their files win.
PACK_PRIORITY = {"copper_furnace": 1, "disable_wooden_tools": 1}
PATH_RE = re.compile(r"^(?:integrated_packs/([^/]+)/)?data/([^/]+)/advancements?/(.+)\.json$")
MODID_RE = re.compile(r'^\s*modId\s*=\s*"([^"]+)"', re.M)

files = {}  # id -> (label, data), last wins
mods = {"minecraft", "neoforge"}
blocks = []  # (label of the filtering jar, namespace regex, path regex)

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
    for n in names:
        if n == "pack.mcmeta" or re.fullmatch(r"resourcepacks/[^/]+/pack\.mcmeta", n):
            try:
                flt = json.loads(z.read(n)).get("filter", {}).get("block", [])
            except Exception:
                continue
            blocks.extend((label, b.get("namespace"), b.get("path")) for b in flt)
    if "META-INF/neoforge.mods.toml" in names:
        mods.update(MODID_RE.findall(z.read("META-INF/neoforge.mods.toml").decode("utf-8", "replace")))
    def priority(n):
        m = PATH_RE.match(n)
        return PACK_PRIORITY.get(m.group(1), 0) if m else 0

    for n in sorted(names, key=priority):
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

def blocked(aid, label):
    ns, path = aid.split(":", 1)
    for blabel, bns, bpath in blocks:
        if blabel == label or label == "datapack":
            continue
        if bns is not None and not re.search(bns, ns):
            continue
        if bpath is None or any(re.search(bpath, f"{d}/{path}.json") for d in ("advancement", "advancements")):
            return True
    return False

for aid in [a for a, (label, _) in files.items() if blocked(a, label)]:
    del files[aid]

def class_annotations(b):
    """Minimal class file reader: returns (class annotations, {field: annotations}), where annotations are
    {annotation descriptor: {element: value}} and only string, enum and nested values are kept."""
    pos = 10
    count = struct.unpack_from(">H", b, 8)[0]
    utf8 = {}
    i = 1
    while i < count:
        tag = b[pos]
        if tag == 1:
            n = struct.unpack_from(">H", b, pos + 1)[0]
            utf8[i] = b[pos + 3:pos + 3 + n].decode("utf-8", "replace")
            pos += 3 + n
        elif tag in (3, 4):
            pos += 5
        elif tag in (5, 6):
            pos += 9
            i += 1
        elif tag in (7, 8, 16, 19, 20):
            pos += 3
        elif tag == 15:
            pos += 4
        else:  # 9, 10, 11, 12, 17, 18
            pos += 5
        i += 1
    pos += 6  # access flags, this class, super class
    pos += 2 + 2 * struct.unpack_from(">H", b, pos)[0]

    def element(p):
        tag = chr(b[p])
        p += 1
        if tag == "s":
            return utf8.get(struct.unpack_from(">H", b, p)[0]), p + 2
        if tag in "BCDFIJSZc":
            return None, p + 2
        if tag == "e":
            return utf8.get(struct.unpack_from(">H", b, p + 2)[0]), p + 4
        if tag == "@":
            return annotation(p)
        n = struct.unpack_from(">H", b, p)[0]
        p += 2
        vals = []
        for _ in range(n):
            v, p = element(p)
            vals.append(v)
        return vals, p

    def annotation(p):
        typ, n = struct.unpack_from(">HH", b, p)
        p += 4
        elems = {}
        for _ in range(n):
            name = utf8.get(struct.unpack_from(">H", b, p)[0])
            elems[name], p = element(p + 2)
        return (utf8.get(typ), elems), p

    def attributes(p):
        annos = {}
        count = struct.unpack_from(">H", b, p)[0]
        p += 2
        for _ in range(count):
            name_idx, length = struct.unpack_from(">HI", b, p)
            if utf8.get(name_idx) == "RuntimeVisibleAnnotations":
                q = p + 6
                n = struct.unpack_from(">H", b, q)[0]
                q += 2
                for _ in range(n):
                    (typ, elems), q = annotation(q)
                    annos[typ] = elems
            p += 6 + length
        return annos, p

    fields = {}
    nfields = struct.unpack_from(">H", b, pos)[0]
    pos += 2
    for _ in range(nfields):
        name = utf8.get(struct.unpack_from(">H", b, pos + 2)[0])
        fields[name], pos = attributes(pos + 6)
    nmethods = struct.unpack_from(">H", b, pos)[0]
    pos += 2
    for _ in range(nmethods):
        _annos, pos = attributes(pos + 6)
    cls_annos, pos = attributes(pos)
    return cls_annos, fields

def humanize(s):
    """Zeta's default config names: camelCase or CamelCase -> 'Camel Case'."""
    s = re.sub(r"(?<=[a-z0-9])(?=[A-Z])", " ", s)
    return s[:1].upper() + s[1:]

def load_toml(name):
    p = os.path.join(inst, "config", name)
    try:
        with open(p, "rb") as f:
            return tomllib.load(f)
    except Exception:
        return None

# zeta:flag -> on/off, from the Quark jars' @ZetaLoadModule and @Config annotations and quark-common.toml
zeta_flags = {}
quark_cfg = load_toml("quark-common.toml")
if quark_cfg:
    cats = quark_cfg.get("categories", {})
    for j in sorted(glob.glob(os.path.join(inst, "mods", "Quark*.jar"))):
        z = zipfile.ZipFile(j)
        for n in z.namelist():
            if not (n.endswith("Module.class") and "/module/" in n):
                continue
            try:
                cls_annos, fields = class_annotations(z.read(n))
            except Exception:
                continue
            load = next((v for k, v in cls_annos.items() if k and k.endswith("/ZetaLoadModule;")), None)
            if load is None:
                continue
            cat = load.get("category")
            display = load.get("name") or humanize(n.rsplit("/", 1)[1][:-len("Module.class")])
            lower = display.lower().replace(" ", "_")
            cat_cfg = quark_cfg.get(cat, {})
            module_on = bool(cats.get(cat, True)) and bool(cat_cfg.get(display, True))
            zeta_flags.setdefault(lower, module_on)
            opts = cat_cfg.get(lower, {})
            for fname, annos in fields.items():
                conf = next((v for k, v in annos.items() if k and k.endswith("/zeta/config/Config;")), None)
                if conf and conf.get("flag"):
                    key = conf.get("name") or humanize(fname)
                    zeta_flags[conf["flag"]] = module_on and bool(opts.get(key, True))

supp_cfg = load_toml("supplementaries-common.toml")
def supp_flag(flag):
    found = []
    def walk(t):
        for k, v in t.items():
            if isinstance(v, dict):
                if k == flag and isinstance(v.get("enabled"), bool):
                    found.append(v["enabled"])
                walk(v)
            elif k == flag and isinstance(v, bool):
                found.append(v)
    if supp_cfg:
        walk(supp_cfg)
    return found[0] if found else None

unknown_flags = set()
def flag_ok(kind, flag):
    v = zeta_flags.get(flag) if kind == "zeta" else supp_flag(flag)
    if v is None:
        unknown_flags.add(f"{kind}:{flag}")
        return True
    return v

# insanelib:feature_enabled -> features turned off in ISO's configs ("Enable <feature>" = false)
features_off = set()
for p in glob.glob(os.path.join(inst, "config", "insanesurvivaloverhaul", "*.toml")):
    features_off.update(re.findall(r'^\s*"Enable ([^"]+)" = false', open(p, encoding="utf-8").read(), re.M))

def cond_ok(c):
    t = c.get("type", "")
    if t == "zeta:flag":
        return flag_ok("zeta", c.get("flag"))
    if t == "supplementaries:flag":
        return flag_ok("supplementaries", c.get("flag"))
    if t == "insanelib:feature_enabled":
        return c.get("feature") not in features_off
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
    if not isinstance(data, dict) or "display" not in data:
        continue
    if not all(cond_ok(c) for c in data.get("neoforge:conditions", [])):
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
if unknown_flags:
    print("Unknown flags, counted as on: " + ", ".join(sorted(unknown_flags)), file=sys.stderr)
