# Field Guide Basics category (survivalreimagined:basics): tutorial pages (virtual entries). write_pages.py writes their
# texts and datapacks/survivalreimagined/data/survivalreimagined/fieldguide/categories/basics.json (icons and unlocks).
# Not in Field Guide's intro category: a category whose path is "intro" always opens the Journal, which lists no entries.
# They explain the rules shared by many mobs, so mob pages only say which rule applies to them
# ("It falls in love on its own", "Its life is long").
# Unlocks ("unlock"):
# - None: unlocked from the start.
# - "breeds" / "lifespan.": by scanning or killing a mob whose page has a shared text starting with it (trigger_on, built
#   from PAGES, so new mobs are added automatically).
# - a list of entity IDs: by scanning or killing one of them.
# - "grant": by a command, here from the hidden advancement survivalreimagined:fieldguide/tiredness_page (first Tired
#   effect), whose reward function runs `fieldguide grant @s only survivalreimagined:tiredness`.
# Field Guide never rescans mobs already discovered, so in existing worlds those pages unlock on a kill or a new mob.
# Sources:
# - Breeding and Aging: ISO's Breeding, Well fed and Aging features (config/insanesurvivaloverhaul/server.toml) and its
#   prevent_breeding tag (Cows, Pigs, Sheep... fall in love on their own; Chickens are in it too, but never do: they only hatch from Eggs). Aging: young
#   animals are small, adults bigger, elders back to normal size and slower; `Die of old age` is false, so elders stay
#   elders (the lifespan tags only set how fast they get there). Adults drop double, elders 30% more (livestock_drops_*).
#   Golden Dandelion: Tiny Takeover Backport. Fail chance and twins hook BabyEntitySpawnEvent, which egg layers and
#   pregnancies never fire (Frog, Sniffer, Ecologics' Penguin): no fail, no twins.
#   Turtles have their own ISO mixin for the fail chance, but still lay one clutch: no twins.
# - Pets: Redomesticate (config/redomesticate.json): trinaryCommandSystem (right-click with an empty hand, not sneaking,
#   cycles wander / stay / follow; mobs in #redomesticate:command_whitelist, the pack adds vibrantparrots:parrot),
#   swingThroughPets, petWontAttackWhenInjured, petBedRespawns (a tamed pet claims a bed by stepping on it), enablePetRoamingRadius (16: a wandering pet with a bed
#   only picks walk targets within that radius of it, and vanilla ignores the restriction when the pet is farther away), its taming
#   definitions (Rabbit Hay Bale, Frog Spider Eye, Axolotl and Ocelot their food, a third of the time). Foxes aren't
#   tameable (tameableFox false), horses don't use beds (tameableHorse false).
# - Tiredness: ISO's Tiredness (sleeping needs the Tired effect and is then allowed by day too, Tired II+ slows you and
#   brings Phantoms, fake mob sounds and steps, more time skipped when more tired, Energy Boost from
#   #insanesurvivaloverhaul:energy_boost such as Cookies).
# - Monsters: Enhanced AI's MPR presets speed_bonus, outside_nerf (outdoors without a full moon) and deepness_buff
#   (health and xray follow range in Overworld caves), its xray range override (half of the mobs), and the zombie and
#   skeleton equipment presets. Wet monsters: ISO's Wet entities `Prevent sun burn`.
M = "minecraft"
JOURNAL = {
    "field_guide": {
        "name": "The Field Guide",
        "icon": "minecraft:textures/item/spyglass.png",
        "unlock": None,
        "texts": [
            "This guide describes the mobs you meet. Open it with B or with its button in your inventory.",
            "To discover a mob, look at it through a Spyglass until the scan is done, or defeat it: its page tells you where it lives, how it behaves and what it's useful for. A locked page gives a hint on where to look, and the pages in this tab unlock as you discover what they talk about.",
            "Some mobs have variants, like Zombies that dig or carry a Fishing Rod, or Withers summoned with more Nether Stars: each one, Default included, is discovered on its own, and its mob's page lets you switch between them. Search a tag like #cow_food in EMI to see what a mob eats.",
            "You can rename entries, rewrite their descriptions and keep notes in the Journal. With Paper in your inventory you can copy a page to give it to others. Discovering every mob rewards you with Emeralds.",
        ],
    },
    "breeding": {
        "name": "Breeding",
        "icon": "minecraft:textures/item/wheat.png",
        "unlock": "breeds",
        "hint": "Discover an animal that breeds to unlock this page.",
        "texts": [
            "Feed two adults of the same kind their food and they fall in love and have a baby. Breeding can fail and sometimes gives twins, and adults need a while before they can breed again.",
            "Many animals, like Cows, Pigs and Sheep, fall in love on their own instead. Feeding them keeps them well fed for a while, and well-fed animals fall in love much more often. In crowded areas they fall in love less, and when it gets too crowded they stop. Each animal's page says whether it falls in love on its own.",
            "Animals that lay eggs when they breed, like Frogs, Turtles and Sniffers, or get pregnant, like Penguins, never have twins, and only Turtles can fail.",
        ],
    },
    "aging": {
        "name": "Aging",
        "icon": "minecraft:textures/item/clock_00.png",
        "unlock": "lifespan.",
        "hint": "Discover an animal that grows old to unlock this page.",
        "texts": [
            "Many animals keep aging after they grow up: young animals are small, adults are bigger, and elders shrink back a little, get slower and fail breeding more often. Once elders, they stay elders. Each animal's page says how fast it ages.",
            "Adults drop more when killed and give more Wool when sheared. Elders still drop more than young animals, but less than adults.",
            "A Golden Dandelion used on a baby stops it from growing up.",
        ],
    },
    "pets": {
        "name": "Pets",
        "icon": "redomesticate:textures/item/feather_on_a_stick.png",
        "unlock": [f"{M}:{m}" for m in ["wolf", "cat", "parrot", "ocelot", "rabbit", "frog", "axolotl"]] + ["vibrantparrots:parrot"],
        "hint": "Discover an animal you can tame to unlock this page.",
        "texts": [
            "Wolves, Cats, Parrots, Ocelots, Rabbits, Frogs and Axolotls can be tamed and become your pets: each one's page says how. Right-click your pet with an empty hand to tell it to follow you, stay put or wander around freely, and a Command Drum gives the same order to all your pets around it. You can't hit your own pets by mistake, and badly hurt pets stop attacking dangerous enemies.",
            "Place a Pet Bed and let your pet step on it to make it its own: if the pet dies, it comes back to its bed the next morning, while a pet without a bed is gone for good. A pet left far behind while following you finds its way to a Wayward Lantern, a Feather on a Stick leads it where you want, and a Deed of Ownership gives it to another player.",
            "A wandering pet has no limits and can wander off for good: only a pet near its own bed stays around the bed, and Wayward Lanterns don't bring wandering pets back. To leave a pet somewhere else, tell it to stay.",
        ],
    },
    "tiredness": {
        "name": "Tiredness",
        "icon": "minecraft:textures/item/phantom_membrane.png",
        "unlock": "grant",
        "hint": "Get tired to unlock this page.",
        "texts": [
            "You get tired by doing tiring things, like running, jumping, swimming, fighting and mining. You can only sleep once you're tired, and then you can sleep during the day too. The more tired you are, the longer you sleep.",
            "Tired, you start hearing monsters and footsteps that aren't there. Very tired, you move and attack more slowly, and Phantoms come hunting you: the more tired you are, the more often they come, the more of them and the bigger.",
            "Cookies and a few other sweet foods give Energy Boost, which slowly makes you less tired.",
        ],
    },
    "monsters": {
        "name": "Monsters",
        "icon": "fieldguide:textures/gui/icons/zombie.png",
        "unlock": [f"{M}:{m}" for m in ["zombie", "husk", "drowned", "zombie_villager", "skeleton", "stray", "bogged",
                                         "creeper", "spider", "cave_spider", "parched"]],
        "hint": "Discover a Zombie, a Skeleton, a Creeper or a Spider to unlock this page.",
        "texts": [
            "Monsters are fast and swim quickly, and many can sense you through walls when you're close. Those that appear under the open sky are a little slower and lose track of you sooner, except under a full moon.",
            "In Overworld caves monsters get tougher the deeper you go: they have more health and sense you through walls from farther away. Zombies and Skeletons are better equipped deep underground and under a full moon, and Zombies under the open sky too. In caves some Zombies are Miners that dig through blocks to reach you, more often the deeper you go.",
            "Monsters that burn in sunlight don't while they're wet: in the rain, in water and for a few seconds after.",
        ],
    },
}

PAGES = {}
