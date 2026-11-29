"""Write Field Guide mob texts as lang keys (idempotent: existing keys are replaced in place, new ones appended,
stale fieldguide.* keys removed). Pass every batch in one call: shared texts can be defined in any batch.
Each mob gets:
- fieldguide.<ns>.<mob>.description: its texts followed by its shared texts, as paragraphs (\\n\\n).
  "{food}" in a shared text becomes the EMI tag search for the mob's food: "<mob>_food", or FOOD_QUERY[mob].
- fieldguide.<ns>.<mob>.hint: shown while the entry is locked. HINTS[(ns, mob)], or else the first sentence of the
  description (where it lives), followed by how to unlock it (a Spyglass scan or a kill: the Animals, Monsters and
  Bosses categories are overridden with both triggers).
- fieldguide.<ns>.<mob>.<variant>.description / .hint for VARIANTS[(ns, mob)][variant] = (text, hint): the variant
  text alone (what sets it apart: the "default" variant, first in the list, shows the mob's description), and its locked
  hint. A text of None (the "default" variant) writes no description, so Field Guide shows the mob's. Variants of
  KILL_TO_UNLOCK mobs, except "default", are only recognized on the server (Progressive Bosses' levels), so their hint
  says to defeat one.
  The variants themselves (how Field Guide recognizes them) are in
  datapacks/survivalreimagined/data/survivalreimagined/fieldguide/variants/.
COMPOSITES[(ns, id)] = {"name"?, "hint"?, "variants": {variant: ((mob_ns, mob), hint)}} groups mobs in one entry
(datapacks/survivalreimagined/data/survivalreimagined/fieldguide/composites/): fieldguide.name.<ns>.<id> (if "name"),
.description (the first variant's mob, unless the id is a mob with its own page), .hint ("hint", or the first variant's
mob's hint) and each variant's .hint. Variant descriptions fall back to each mob's own page in Field Guide.
JOURNAL[id] = {name, icon, texts, unlock, hint} gives the Basics pages: fieldguide.name.survivalreimagined.<id>,
.description, .hint (locked pages) and datapacks/survivalreimagined/data/survivalreimagined/fieldguide/categories/
basics.json (see pages_journal.py for the unlock rules).
Usage: python -I write_pages.py <assets_dir> <batch_module.py> [<batch_module.py> ...]"""
import json, os, re, sys, runpy

assets, batches = sys.argv[1], [runpy.run_path(b) for b in sys.argv[2:]]
SHARED, FOOD_QUERY, HINTS, VARIANTS, COMPOSITES, JOURNAL, KILL = {}, {}, {}, {}, {}, {}, set()
for B in batches:
    SHARED.update(B.get("SHARED", {}))
    FOOD_QUERY.update(B.get("FOOD_QUERY", {}))
    HINTS.update(B.get("HINTS", {}))
    VARIANTS.update(B.get("VARIANTS", {}))
    COMPOSITES.update(B.get("COMPOSITES", {}))
    JOURNAL.update(B.get("JOURNAL", {}))
    KILL |= set(B.get("KILL_TO_UNLOCK", ()))

MOB_HINT = "Observe it with a Spyglass or defeat it to discover more."
INLINE = ("breeds", "lifespan.")
SCAN_VARIANT_HINT, KILL_VARIANT_HINT = "Observe one with a Spyglass or defeat one to discover it.", "Defeat one to discover it."

lang_path = os.path.join(assets, "survivalreimagined", "lang", "en_us.json")
raw = open(lang_path, encoding="utf-8").read()
json.loads(raw)
lines = raw.rstrip().rstrip("}").rstrip().split("\n")

new, mobs = {}, 0
for B in batches:
    for (ns, mob), (texts, shared) in B["PAGES"].items():
        key = f"fieldguide.{ns}.{mob}"
        assert key + ".description" not in new, key
        food = FOOD_QUERY.get(mob, mob + "_food")
        paragraphs = list(texts)
        for i, s in enumerate(shared):
            text = SHARED[s].replace("{food}", food)
            if i and s.startswith(INLINE) and shared[i - 1].startswith(INLINE):
                paragraphs[-1] += " " + text  # short rule lines (breeding, lifespan) share one paragraph
            else:
                paragraphs.append(text)
        desc = "\n\n".join(paragraphs)
        kill = (ns, mob) in KILL
        where = HINTS.get((ns, mob)) or re.match(r"(.+?[.!?])(\s|$)", texts[0]).group(1)
        new[key + ".description"] = desc
        new[key + ".hint"] = where + " " + MOB_HINT
        for variant, (text, hint) in VARIANTS.get((ns, mob), {}).items():
            if text is not None:
                new[f"{key}.{variant}.description"] = text
            new[f"{key}.{variant}.hint"] = hint + " " + (KILL_VARIANT_HINT if kill and variant != "default" else SCAN_VARIANT_HINT)
        mobs += 1
missing = set(VARIANTS) - {k for B in batches for k in B["PAGES"]}
assert not missing, missing
for (ns, cid), comp in COMPOSITES.items():
    key = f"fieldguide.{ns}.{cid}"
    first = f"fieldguide.{'.'.join(next(iter(comp['variants'].values()))[0])}"
    if "name" in comp:
        new[f"fieldguide.name.{ns}.{cid}"] = comp["name"]
    new.setdefault(key + ".description", new[first + ".description"])
    new[key + ".hint"] = comp["hint"] + " " + MOB_HINT if "hint" in comp else new[first + ".hint"]
    for variant, (mob, hint) in comp["variants"].items():
        assert f"fieldguide.{'.'.join(mob)}.description" in new, mob
        new[f"{key}.{variant}.hint"] = hint + " " + SCAN_VARIANT_HINT
basics = []
for jid, page in JOURNAL.items():
    new[f"fieldguide.name.survivalreimagined.{jid}"] = page["name"]
    new[f"fieldguide.survivalreimagined.{jid}.description"] = "\n\n".join(page["texts"])
    entry = {"type": "virtual_entry", "id": "survivalreimagined:" + jid, "virtual_type": "tutorial", "icon": page["icon"]}
    unlock = page["unlock"]
    if unlock is None:
        entry["unlock"] = {"unlocked_by_default": True}
    else:
        new[f"fieldguide.survivalreimagined.{jid}.hint"] = page["hint"]
        if isinstance(unlock, str) and unlock != "grant":
            unlock = sorted(f"{ns}:{mob}" for B in batches for (ns, mob), (_, shared) in B["PAGES"].items()
                            if any(s.startswith(unlock) for s in shared))
        if unlock != "grant":
            assert unlock, jid
            # Field Guide matches trigger_on against its prefixed entry ids (entity:<ns>/<mob>), and a scanned composite
            # mob sends the composite's id, so composites with a listed mob are added too.
            mobs_on = set(unlock)
            unlock = sorted({"entity:" + m.replace(":", "/") for m in mobs_on}
                            | {f"entity:{cns}/{cid}" for (cns, cid), comp in COMPOSITES.items()
                               if any(":".join(mob) in mobs_on for mob, _ in comp["variants"].values())})
            entry["unlock"] = {"triggers": ["scan", "kill"], "trigger_on": unlock}
    basics.append(entry)
if JOURNAL:
    # The Basics category, after the Journal (sort_index 1).
    new["category.survivalreimagined.fieldguide.basics"] = "Basics"
    basics_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "datapacks", "survivalreimagined",
                               "data", "survivalreimagined", "fieldguide", "categories", "basics.json")
    os.makedirs(os.path.dirname(basics_path), exist_ok=True)
    open(basics_path, "w", encoding="utf-8", newline="\n").write(json.dumps(
        {"sort_index": 2, "icon": "fieldguide:textures/gui/icons/info.png", "contents": basics}, indent=2) + "\n")

# Field Guide's Animals, Monsters and Bosses categories (data/fieldguide/fieldguide/categories/), overridden with both
# unlock triggers. Field Guide lists entries by entity id, so group_by gets one exact id query per entry ("=ns:id", any
# language), sorted by English name (from the vanilla jar, the mods' jars and the pack's lang). Which category a mob is
# in only shows in game (its MobCategory), so every category gets the whole list: queries matching nothing are ignored.
# Composites take the place of their mobs. replace only clears the entries: icon and sort_index stay the mod's.
VANILLA_JAR = r"d:/Giochi/Minecraft/Apps/CurseForge/Install/versions/1.21.1/1.21.1.jar"
pack_root = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..")
import glob, zipfile
names, lang_file = {}, re.compile(r"^assets/[^/]+/lang/en_us\.json$")
for jar in [VANILLA_JAR] + sorted(glob.glob(os.path.join(pack_root, "mods", "*.jar"))):
    with zipfile.ZipFile(jar) as z:
        for n in z.namelist():
            if lang_file.match(n):
                try:
                    names.update(json.loads(z.read(n).decode("utf-8-sig")))
                except ValueError:
                    pass  # a few mods ship lang files with comments
names.update(json.loads(raw))
names.update(new)
parts = {mob for comp in COMPOSITES.values() for mob, _ in comp["variants"].values()}
order = [(ns, mob) for B in batches for (ns, mob) in B["PAGES"] if (ns, mob) not in parts or (ns, mob) in COMPOSITES]
order += [k for k in COMPOSITES if k not in order]
def mob_name(ns, mob):
    name = names.get(f"fieldguide.name.{ns}.{mob}") or names.get(f"entity.{ns}.{mob}")
    assert name, (ns, mob)
    return name
order.sort(key=lambda k: (mob_name(*k).lower(), k))
for cat, strategy in (("animals", "animals"), ("monsters", "monsters"), ("bosses", "tag:fieldguide:bosses")):
    cat_json = {"replace": True, "group_by": [f"={ns}:{mob}" for ns, mob in order],
                "contents": [{"type": "auto_populate", "strategy": strategy, "unlock": {"triggers": ["scan", "kill"]}}]}
    open(os.path.join(pack_root, "datapacks", "survivalreimagined", "data", "fieldguide", "fieldguide", "categories",
                      cat + ".json"), "w", encoding="utf-8", newline="\n").write(json.dumps(cat_json, indent=2) + "\n")

def entry(k, v):
    return "\t" + json.dumps(k, ensure_ascii=False) + ": " + json.dumps(v, ensure_ascii=False)

key_re = re.compile(r'^\t"([^"]+)":')
out_lines, seen = [], set()
for l in lines:
    m = key_re.match(l)
    if m and m.group(1).startswith("fieldguide.") and m.group(1) not in new:
        continue  # stale Field Guide key
    if m and m.group(1) in new:
        l = entry(m.group(1), new[m.group(1)])
        seen.add(m.group(1))
    out_lines.append(l.rstrip(","))
out_lines += [entry(k, v) for k, v in new.items() if k not in seen]
body = [l for l in out_lines if l.strip()]
head = body.index("{")
out = "{\n" + ",\n".join(body[head + 1:]) + "\n}\n"
json.loads(out)
open(lang_path, "w", encoding="utf-8", newline="\n").write(out)
print(mobs, "mobs,", sum(len(v) for v in VARIANTS.values()), "variants,", len(COMPOSITES), "composites,", len(JOURNAL), "journal pages")
