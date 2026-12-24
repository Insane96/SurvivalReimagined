SHARED = {
    "zombie.1": "Zombies come in different sizes. They climb ladders, sprint when close and bite back if you hit them without a weapon. Some lunge at you, some carry a Fishing Rod to pull you in or Void Pearls to reach you, some pick up other mobs and throw them at you, and some ride other mobs. Leaders wear a black banner and armor, always hold a weapon or a tool, and call others to help.",
    "zombie.2": "They're better equipped under a full moon, under the open sky and deep underground. Some are miners that dig their way to you: in caves, more often the deeper you go, and a few outside on full moon nights.",
    "drowned.2": "They're better equipped under a full moon, under the open sky and deep underground.",
    "skeleton": "Skeletons shoot arrows from a long range and back away if you get close, but aren't very accurate. They wear armor more often under a full moon and deep underground, and they come in different sizes. They climb ladders, some ride other mobs and leaders, with a black banner and armor, fight up close with a weapon or a tool and call others to help.",
}

M = "minecraft"
Z = ["zombie.1", "zombie.2"]
PAGES = {
    (M, "bogged"): (["Lives in Mangrove Swamps and comes out of the trial spawners of Trial Chambers and Adventure Dungeons. Some are found in Jungle Temples. A Skeleton covered in mushrooms whose arrows poison you. It burns in sunlight, and Shears take its mushrooms."], ["skeleton"]),
    (M, "breeze"): (["Only comes out of the trial spawners of Trial Chambers and Hellish Trials. It hops around quickly and shoots Wind Charges that knock you back, and arrows and other projectiles bounce off it."], []),
    (M, "cave_spider"): (["Lives in Sulfur Caves and comes from the spawners in Mineshafts and Strongholds. Some of the Spiders in caves are Cave Spiders instead. A small Spider that climbs walls, but not Glazed Terracotta or while wet, fits through narrow gaps and poisons you with its bite. It barely takes fall damage, sometimes rides other mobs and throws webs that slow you down and poison you."], []),
    (M, "creeper"): ([
        "Lives almost everywhere in the Overworld. It sneaks up on you silently and blows up when close, breaking blocks around it. Cats and Ocelots scare it away, and lightning charges it, making its blast bigger.",
        "Many can blow up through walls, some keep walking while lit and some circle around you. A few blast holes in walls to let other monsters in, and rarely one is Angry, with a much bigger explosion. Now and then one lights itself and launches at you. Another explosion can set it off.",
    ], []),
    (M, "drowned"): (["Lives in oceans, rivers and Dripstone Caves. An underwater Zombie: some throw Tridents. It attacks during the day too and only starts burning in sunlight after a while. It jumps out of water, swims fast and steals your air when it hits. In oceans, half of them ride a Zombie Nautilus."], ["zombie.1", "drowned.2"]),
    (M, "enderman"): (["Lives almost everywhere, in all three dimensions. A tall, neutral monster that wanders around picking up and moving blocks. It attacks if you look at it, even from the side, unless you wear a Carved Pumpkin on your head. It teleports away from arrows, and water and rain hurt it. It climbs ladders, and if you attack it from where it can't reach, it teleports. It can also teleport other monsters next to you."], []),
    (M, "endermite"): (["Sometimes comes out of a thrown Void Pearl. Also found in Strongholds and in the spawners of some ruins. A tiny bug that bites, and Voidmen attack it on sight. Catch it in a Cage."], []),
    (M, "evoker"): (["Lives in Woodland Mansions and joins raids. An Illager spellcaster: it summons rows of biting fangs from the ground and calls Vexes, which die with it. It opens doors and slowly heals over time."], []),
    (M, "guardian"): (["Comes out of the trial spawners of Ocean Monuments, and also lives deep down in deep oceans: those are smaller and much weaker. A spiky fish that charges a laser beam at you, and its spikes hurt you when you hit it. It deals magic damage."], []),
    (M, "husk"): (["Lives in Deserts and is found in Desert Temples. A desert Zombie that doesn't burn in sunlight. In Deserts it can ride a Camel Husk, with a Parched behind it."], Z),
    (M, "phantom"): (["Comes at night for players who are very tired and under the open sky, more often, in larger groups and bigger the more tired they are, and these Phantoms only go after tired players, most often the most tired. It also lives in some Nether biomes and in the Shadowlands of the Void, where it attacks anyone. It circles high in the sky and swoops down to bite, burns in sunlight and is scared of Cats. Comes in random sizes, some very big. Its hits slow you down more and more and make you fall slowly, and it grabs you and carries you up in the air until you hit it back."], []),
    (M, "pillager"): (["Lives in Pillager Outposts and Woodland Mansions, and comes in patrols, led by a captain carrying a banner, and in raids. An Illager with a Crossbow: it shoots accurately from a long range, sometimes keeps its distance, opens doors and slowly heals over time."], []),
    (M, "ravager"): (["Comes with raids, and some are kept in Woodland Mansions. A huge beast that charges and headbutts, breaks leaves and crops in its way and roars to knock back everything around it. Other Illagers sometimes ride it. It slowly heals over time."], []),
    (M, "silverfish"): (["Hides in infested blocks in Strongholds and mountains, and comes from Stronghold spawners and Urns broken in caves. A small bug that bursts out when you break the block it's hiding in. When hurt, it wakes up many Silverfish hiding nearby. Catch it in a Cage."], []),
    (M, "skeleton"): (["Lives almost everywhere in the Overworld and in some Nether biomes. Also comes from Dungeon spawners. It burns in sunlight, and one that stays in Powder Snow turns into a Stray. Rarely, one has a Quiver."], ["skeleton"]),
    (M, "slime"): (["Lives underground in slime chunks and in swamps, and comes out of Urns broken in caves. A bouncing cube that splits into smaller Slimes when killed, down to tiny ones. It can be huge, jumps often and only hurts when it jumps at you or lands on you, not by touching you. It takes no fall damage. Small ones can be picked up with a Bucket and the tiniest caught in a Cage or a Jar. A Slime killed on a Magma Block splits into Magma Cubes."], []),
    (M, "spider"): (["Lives almost everywhere in the Overworld and comes from Dungeon spawners. It climbs walls, but not Glazed Terracotta or while wet, and only attacks in the dark, unless you hit it. It barely takes fall damage and other monsters sometimes ride it. It throws webs that slow you down."], []),
    (M, "stray"): (["Lives in Snowy Plains and Ice Spikes, and comes out of the trial spawners of Trial Chambers and Adventure Dungeons. A frozen Skeleton whose arrows slow you down. It burns in sunlight."], ["skeleton"]),
    (M, "vex"): (["Summoned by Evokers, and dies with its Evoker. Also comes from spawners in Nether Sanctums. A small flying spirit with a sword that flies through walls. It goes down in a few hits. Catch it in a Cage."], []),
    (M, "vindicator"): (["Lives in Woodland Mansions and joins raids. An Illager with an Axe: some lunge at you. It opens doors and slowly heals over time."], []),
    (M, "warden"): (["Summoned by the Sculk Shriekers of Ancient Cities, in the Deep Dark. Two warnings are enough to summon it, and they take a long time to wear off. It's blind: it finds you by the vibrations of your steps, which it hears from far away, and by smell, so crouch and keep quiet. It's extremely strong, steps up full blocks, wraps the area in Darkness and fires a Sonic Boom through walls, both with a long reach, and burrows back down if it finds no one for a while."], []),
    (M, "witch"): (["Lives almost everywhere in the Overworld and in Swamp Huts, and joins raids. It throws harmful potions at you, many kinds, quickly and from far away, and often drinks potions to heal and protect itself. It also throws helpful ones at nearby monsters, sometimes keeps its distance and slowly heals over time."], []),
    (M, "zombie"): (["Lives almost everywhere in the Overworld and comes from Dungeon spawners. It attacks players and Villagers, burns in sunlight and on Hard breaks down wooden doors. One that stays underwater turns into a Drowned. Some nights, a horde of Zombies comes for a player who has spent a long time in the same area."], Z),
    (M, "zombie_villager"): ([
        "Lives almost everywhere in the Overworld and fills the abandoned villages; a few are also in Igloos and Strongholds. It burns in sunlight, but those in structures don't. A Villager killed by a Zombie always turns into one.",
        "Curing them is the only way to get Villagers: give a Golden Carrot to one under Weakness. Once cured, it needs a day to recover before it trades or works. Cured Villagers have no job and take one from a free job site nearby, except those that had already traded before turning, which keep their job and trades.",
    ], Z),
}

HINTS = {
    (M, "phantom"): "Comes at night for players who are very tired and under the open sky, and also lives in some Nether biomes and in the Shadowlands of the Void.",
    (M, "guardian"): "Comes out of the trial spawners of Ocean Monuments, and also lives deep down in deep oceans.",
    (M, "pillager"): "Lives in Pillager Outposts and Woodland Mansions, and comes in patrols and raids.",
    (M, "silverfish"): "Hides in infested blocks in Strongholds and mountains.",
    (M, "vex"): "Summoned by Evokers.",
    (M, "zombie_villager"): "Lives almost everywhere in the Overworld and fills the abandoned villages.",
}

# Datapack variants (data/survivalreimagined/fieldguide/variants/), recognized by what the mob holds, which the client
# sees: Field Guide checks the scanned mob's data on the client. Miners hold a Wooden Pickaxe in the off-hand (the
# pack's MPR miner_mobs preset), Fishers a Fishing Rod and Pearlers Ender Pearls, also in the off-hand. Husks only
# spawn under the open sky, so their Miners come only from Enhanced AI's full moon chance (MINER_OUTSIDE). Drowned
# get no Miner: both of Enhanced AI's miner rules skip mobs in water, where Drowned spawn. Leaders wear the black Mojang banner on their head (the pack's MPR
# leaders preset, which also gives them armor), for every mob in #enhancedai:mobs/leaders. Leaders always hold a weapon
# (leaders_weapons_*): Zombies keep what they spawned with or get one from Enhanced AI's pool, tools included;
# Skeletons get one from the same pool instead of the bow, so they fight in melee.
NORMAL = (None, "An ordinary one.")  # the "default" variant: the mob's own description
MINER = ("A Miner holds a pickaxe in its other hand and digs through blocks to reach you. Miners live in caves, more often the deeper you go, and a few roam outside on full moon nights.", "One with a pickaxe in its other hand, found in caves and outside on full moon nights.")
MINER_OUTSIDE = ("A Miner holds a pickaxe in its other hand and digs through blocks to reach you. A few roam outside on full moon nights.", "One with a pickaxe in its other hand, found on full moon nights.")
FISHER = ("A Fisher holds a Fishing Rod in its other hand and pulls you in or your equipment with it.", "One with a Fishing Rod in its other hand.")
LEADER = ("A Leader wears a black banner on its head and a full set of armor, always holds a weapon or a tool, and calls other monsters to help when hurt.", "One with a black banner on its head.")
LEADER_SKELETON = ("A Leader wears a black banner on its head and a full set of armor, fights up close with a weapon or a tool instead of a bow, and calls other monsters to help when hurt.", "One with a black banner on its head.")
PEARLER = ("A Pearler holds Void Pearls in its other hand and throws them to reach you.", "One with Void Pearls in its other hand.")
VARIANTS = {
    (M, "zombie"): {"default": NORMAL, "miner": MINER, "fisher": FISHER, "pearler": PEARLER, "leader": LEADER},
    (M, "zombie_villager"): {"default": NORMAL, "miner": MINER, "fisher": FISHER, "pearler": PEARLER, "leader": LEADER},
    (M, "drowned"): {"default": NORMAL, "fisher": FISHER, "pearler": PEARLER, "leader": LEADER},
    (M, "husk"): {"default": NORMAL, "miner": MINER_OUTSIDE, "fisher": FISHER, "pearler": PEARLER, "leader": LEADER},
    (M, "skeleton"): {"default": NORMAL, "leader": LEADER_SKELETON},
    (M, "stray"): {"default": NORMAL, "leader": LEADER_SKELETON},
    (M, "bogged"): {"default": NORMAL, "leader": LEADER_SKELETON},
}
