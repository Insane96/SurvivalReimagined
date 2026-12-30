SHARED = {}

M = "minecraft"
PAGES = {
    (M, "blaze"): (["Lives in Nether Fortresses and other Nether structures, and in Infernal Dunes and Volcanic Deltas. Also comes from spawners and from the trial spawners of Hellish Trials. It floats in the air, can't be set on fire and shoots bursts of fireballs that vary in length and speed, sometimes with two fireballs at a time. Water and Snowballs hurt it."], []),
    (M, "elder_guardian"): (["Lives in Ocean Monuments, some waiting in place and some coming out of trial spawners. A huge, slow Guardian that fires the same laser beam and now and then gives Mining Fatigue to players nearby, so you can barely mine. It has extra absorption hearts, heals a little with each hit and calls Elder Minions, weaker Guardians that swim faster. Every Elder Guardian killed makes the others nearby stronger: tougher, quicker to attack and to call minions."], []),
    (M, "ghast"): (["Lives in Nether Wastes, Soul Sand Valleys, Basalt Deltas and other open Nether biomes. A huge floating ghost that cries and shoots exploding fireballs from far away, even from well above or below you: hit a fireball back to send it at the Ghast. It sometimes shoots several in a row, and some keep shooting even when they can't see you, faster, to blast through cover."], []),
    (M, "hoglin"): (["Lives in Crimson Forests and Bastion Remnants. A big beast that attacks on sight and tosses you into the air with its tusks. Warped Fungus, Nether Portals and Respawn Anchors scare it away. Taken to the Overworld or the Void, it turns into a Zoglin."], ["food", "breeds_alone"]),
    (M, "magma_cube"): (["Lives in Basalt Deltas, Nether Wastes and many other Nether biomes, and in Nether Fortresses and other Nether structures, some from spawners. A bouncing cube of magma that can't burn and splits into smaller cubes when killed. It can be huge, jumps often, moves fast in lava and only hurts when it jumps at you or lands on you, not by touching you. A Slime killed on a Magma Block splits into Magma Cubes. Catch the tiniest ones in a Cage or a Jar."], []),
    (M, "piglin"): (["Lives in Crimson Forests, Nether Wastes and Ash Barrens, and in Bastion Remnants and other Nether structures. It attacks you unless you wear a piece of golden armor, and gets angry if you open chests or mine gold near it. Throw it a Gold Ingot and it gives you something in exchange. Taken to the Overworld it turns into a Zombified Piglin. It climbs ladders and sprints when close, and some lunge at you."], []),
    (M, "piglin_brute"): (["Only found in Bastion Remnants and a few other Nether structures, some from spawners. A Piglin guard with an Axe that attacks even players wearing gold and can't be traded with. It climbs ladders and sprints when close, and some lunge at you."], []),
    (M, "shulker"): (["Lives in Void Cities and Void Gate Fortresses. It sits on walls disguised as a block, opens its shell to shoot bullets that chase you and teleports away when hurt. It's very armored when closed, less when partway open and a little when open. Once badly hurt it only opens partway while shooting, and when almost dead it stays closed if you're close. Its bullets give a strong, short Levitation and vanish when it dies."], []),
    (M, "strider"): (["Lives on the lava seas of almost every Nether biome. It walks on lava and shivers and slows down out of it. Put a Saddle on it to ride it across lava, and steer it with a Warped Fungus on a Stick. Shears take the Saddle back."], ["food", "breeds_alone"]),
    (M, "wither_skeleton"): (["Lives in Nether Fortresses and other Nether structures, and in Withered Forests. A tall, black Skeleton with a Stone Sword whose hits wither you. It doesn't burn and sometimes drops its skull, used to build the Wither. It climbs ladders and sprints when close, and some lunge at you. Wither Skeletons come in different sizes. Some carry a Bow: they shoot from a long range, back away if you get close and their arrows wither you."], []),
    (M, "zoglin"): (["A Hoglin taken to the Overworld or the Void turns into one. Also comes from spawners in some ruins. It attacks every living thing near it, other mobs included, and nothing scares it."], []),
    (M, "zombified_piglin"): (["Lives in Nether Wastes and Crimson Forests, and in Nether Fortresses and other Nether structures. It leaves you alone until you hit one: then every Zombified Piglin nearby comes for you. Zombified Piglins come in different sizes. It climbs ladders, sprints when close and bites back if you hit it without a weapon, and some lunge at you. It sometimes picks up other mobs and throws them at you, and sometimes rides other mobs."], []),
}

# Bosses: they have no spawn egg. They unlock with a Spyglass scan or by killing them: the pack empties
# fieldguide:kill_to_unlock (the client won't scan mobs in it) and gives the Bosses category both triggers.
# Progressive Bosses replaces every vanilla Wither with its own progressivebosses:wither (WitherFeature.onVanillaWitherSpawn),
# so that is the entry players unlock: minecraft:wither is blacklisted and progressivebosses:wither is in fieldguide:bosses.
PB = "progressivebosses"
KILL_TO_UNLOCK = {(M, "ender_dragon"), (PB, "wither"), (M, "elder_guardian")}
PAGES |= {
    (M, "ender_dragon"): ([
        "Lives in the Void, flying around the central island and perching on the portal in its middle. Killing it opens the portal back home and a gateway to the outer islands. It can be respawned with four Void Crystals on the exit portal. Respawning it with four Corrupted Void Crystals, made from a Dragon Egg and four Void Crystals, summons the much stronger Corrupted Dragon.",
        "It heals over time and from the Void Crystals on top of the obsidian towers, more from Corrupted ones, and destroying a crystal while it's healing the Dragon hurts it. Crystals are immune to explosions, many towers are caged and some hide a crystal inside. Once it's below half health, it can bring crystals back, together with Phantoms.",
        "Hitting it in flight hurts it more than when it's perched, and explosions barely hurt it. Damage makes it angry, faster and more aggressive. It shoots acid balls that leave a lingering cloud, charges at you, calls Shulker minions and sometimes stops to charge a blast that throws you far away.",
    ], []),
    (PB, "wither"): ([
        "Built from four Soul Sand or Soul Soil and three Wither Skeleton Skulls. Putting Corrupted Soul Sand in the middle, made with one, two or three Nether Stars, summons a stronger Wither: Armored, Summoner or Ultimate. The Ultimate Wither can only be summoned in the Nether.",
        "A flying three-headed boss that attacks every living thing except the undead, breaks the blocks around it and fires skulls that explode and wither what they hit. It heals over time and from the mobs it kills, fires bursts of skulls when hit, and charges at you once it's below half health or when it can't see you. It explodes when it dies, so get away.",
        "The Armored Wither is covered in armor, the Summoner calls Wither Minions, some with Bows, and heals much faster, and the Ultimate does all of this and hits harder. Their explosions break even blocks that resist the normal Wither.",
    ], []),
}

PAGES |= {
    (PB, "wither_minion"): (["Called by the Summoner and Ultimate Withers. A Wither Skeleton that carries a Stone Sword or a Bow and whose hits wither you. It always knows where you are, even through walls, attacks every mob that isn't undead and protects its Wither."], []),
}

HINTS = {
    (M, "elder_guardian"): "Lives in Ocean Monuments.",
    (M, "magma_cube"): "Lives in many Nether biomes and in Nether structures.",
    (M, "ender_dragon"): "Lives in the Void.",
}

# Datapack variants (data/survivalreimagined/fieldguide/variants/): Progressive Bosses keeps the level in the server's
# NeoForgeData, so the boss variants unlock by killing the boss, which Field Guide checks on the server.
# The Archer, Angry and Charged variants are recognized on the client (held Bow, custom name, powered).
# Every mob with variants also has a "default" one (text None: the mob's own description), first in the datapack with
# an NBT no mob has: Field Guide gives the id "default" to mobs that match no variant, so it catches the others (for the
# bosses also every scanned one, as the level isn't on the client). Variant texts only say what sets them apart.
VARIANTS = {
    (PB, "wither"): {
        "default": (None, "Summon it with plain Soul Sand or Soul Soil."),
        "armored": ("The Armored Wither, summoned with Corrupted Soul Sand made with one Nether Star. It's covered in armor, and its explosions break even blocks that resist the normal Wither.", "Summon it with Corrupted Soul Sand made with one Nether Star."),
        "summoner": ("The Summoner Wither, summoned with Corrupted Soul Sand made with two Nether Stars. It calls Wither Minions, some with Bows, heals much faster, and its explosions break even blocks that resist the normal Wither.", "Summon it with Corrupted Soul Sand made with two Nether Stars."),
        "ultimate": ("The Ultimate Wither, summoned in the Nether with Corrupted Soul Sand made with three Nether Stars. It's covered in armor, calls Wither Minions, heals much faster and hits harder, and its explosions break even blocks that resist the normal Wither.", "Summon it in the Nether with Corrupted Soul Sand made with three Nether Stars."),
    },
    (M, "ender_dragon"): {
        "default": (None, "The one in the Void, or one respawned with Void Crystals."),
        "corrupted": ("The Corrupted Dragon, respawned with four Corrupted Void Crystals. It's much stronger, and the Corrupted Void Crystals heal it more.", "Respawn the Dragon with four Corrupted Void Crystals."),
    },
    (M, "wither_skeleton"): {
        "default": (None, "An ordinary one."),
        "archer": ("An Archer carries a Bow instead of a sword and shoots arrows that wither you.", "A Wither Skeleton with a Bow."),
    },
    (M, "creeper"): {
        "default": (None, "An ordinary one."),
        "angry": ("An Angry Creeper is named and gives off particles, its explosion is much bigger and it drops much more loot.", "A rare Creeper named Angry Creeper."),
        "charged": ("A Charged Creeper has been struck by lightning: it glows and its explosion is bigger.", "A Creeper struck by lightning."),
    },
}
