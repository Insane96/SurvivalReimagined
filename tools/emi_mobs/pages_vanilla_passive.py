SHARED = {
    # The rules behind these are explained in the Basics pages (pages_journal.py).
    "breeds_alone": "It falls in love on its own (see Breeding).",
    "breeds": "Feed it to breed it (see Breeding).",
    "lifespan.very_short": "It ages very quickly (see Aging).",
    "lifespan.short": "It ages quickly (see Aging).",
    "lifespan.medium": "It ages at a medium pace (see Aging).",
    "lifespan.long": "It ages slowly (see Aging).",
    "lifespan.very_long": "It ages very slowly (see Aging).",
    "food": "Search #{food} in EMI to see what it eats.",
    "equine": "All of its kind have the same stats. Once tamed, it stays near where you dismount it.",
}

# EMI tag searches that "<mob>_food" would get wrong (#horse_food also finds #minecraft:zombie_horse_food).
FOOD_QUERY = {"horse": "minecraft:horse_food"}

M = "minecraft"
PAGES = {
    (M, "allay"): (["Found in the cages of Pillager Outposts, in Woodland Mansions and in Adventure Dungeons. Give it an item and it collects copies of it lying around and brings them to you, or to a Note Block it has heard playing. While it dances to a Jukebox, giving it an Amethyst Shard duplicates it. Catch it in a Cage or a Jar."], []),
    (M, "armadillo"): (["Lives in Badlands. It's shy: it rolls up into its shell when a threat is near, and Spiders are afraid of it. It sheds Scutes now and then, which drop as a block you can place and stack. Scutes are used to make Wolf Armor. Catch it in a Cage."], ["food", "breeds_alone"]),
    (M, "axolotl"): (["Lives in Lush Caves, and a few are kept in Woodland Mansions. It hunts fish and underwater monsters, helps you when you fight underwater and plays dead to recover when hurt. Tame it with its food, though it may take a few tries, to make it your pet (see Pets). It dries out if it stays out of water too long. Catch it with a Water Bucket."], ["food", "breeds_alone"]),
    (M, "bat"): (["Lives in caves almost everywhere in the Overworld. Also flies out of Urns broken in caves. It's harmless: it flutters around in the dark and hangs upside down from ceilings. Catch it in a Cage."], []),
    (M, "bee"): (["Comes from Bee Nests on trees in Plains, Meadows, Flower and Birch Forests and Cherry Groves, and from Beehives. Bees collect pollen from flowers, help nearby crops grow and fill the hive with honey. Use Shears on a full hive for Honeycomb or a Glass Bottle for Honey; a Campfire below keeps the Bees calm. Hitting a Bee or breaking its hive angers the others, and a Bee that stings you dies soon after. Catch it in a Cage or a Jar."], ["food", "breeds", "lifespan.very_short"]),
    (M, "camel"): (["Lives in Deserts. Put a Saddle on it to ride it: it carries two players, is tall enough to keep you out of reach of many monsters and can dash forward. A Chest can be put on it."], ["food", "breeds_alone", "lifespan.very_long"]),
    (M, "cat"): (["Shows up in villages built by players, when they have enough beds, and a black Cat lives in Swamp Huts. Tamed Cats are your pets (see Pets): they sit on beds and chests, scare away Creepers and Phantoms, and sometimes bring you a gift when you wake up. Cats slowly heal over time. Once tamed, you can catch it in a Cage."], ["food", "breeds_alone"]),
    (M, "chicken"): ([
        "Lives in plains, forests, taigas, jungles, savannas and Swamps. It lays Eggs, and a thrown Egg sometimes hatches a chick: it's the only way to get more Chickens, as they can't be bred. It flaps its wings to fall slowly.",
        "Feed it Melon, Pumpkin or Torchflower Seeds to make it lay Eggs faster for a while: other seeds just make it follow you. With many Chickens nearby it lays Eggs more slowly. Right-click one with an empty hand to carry it on your head: it slows your falls, but also your walking. Catch it in a Cage.",
    ], ["lifespan.short"]),
    (M, "cod"): (["Lives in temperate and cold oceans. It swims in schools and comes in random sizes. Catch it with a Water Bucket."], []),
    (M, "cow"): (["Lives in plains, forests, taigas, jungles, savannas and Swamps. Milk it with a Bucket, but only once in a while. Catch a baby in a Cage."], ["food", "breeds_alone", "lifespan.long"]),
    (M, "dolphin"): (["Lives in temperate and warm oceans. Dolphins play around boats and swimming players, and swimming next to one makes you faster. Feed one a fish and it leads you to a nearby treasure. They need to come up for air."], []),
    (M, "donkey"): (["Lives in Plains, Meadows and Savannas. Tame it by riding it until it stops throwing you off, then put a Saddle on it to steer it. Slower than a Horse and with a lower jump, but it can carry a Chest. It swims with you on its back. A tamed Donkey and a tamed Horse can have a Mule."], ["food", "equine", "breeds_alone", "lifespan.very_long"]),
    (M, "fox"): (["Lives in taigas, groves and many forests. Foxes are shy and run from players. They sleep during the day, hunt small animals like Chickens, Rabbits and Squirrels at night, and carry an item in their mouth. It slowly heals over time. Catch it in a Cage."], ["food", "breeds_alone"]),
    (M, "frog"): (["Lives in Swamps and Mangrove Swamps. Frogs come in three kinds, depending on the climate the Tadpole grew up in. They catch small Slimes and Magma Cubes with their tongue: a Magma Cube eaten by a Frog drops a Froglight of the Frog's kind. Tame it with a Spider Eye, though it may take a few tries, to make it your pet (see Pets). Catch it in a Cage or a Jar."], ["food", "breeds_alone"]),
    (M, "glow_squid"): (["Lives in dark water almost everywhere in the Overworld, mostly in underwater caves. Comes in random sizes. It glows in the dark, and its Glow Ink Sacs make Signs and Item Frames glow."], []),
    (M, "goat"): (["Lives on snowy slopes and peaks. Goats jump very high and sometimes ram mobs and players, which can knock you off a cliff. A Goat that rams a tree or stone can drop a Goat Horn. Milk it with a Bucket, but only once in a while. Catch a baby in a Cage."], ["food", "breeds_alone"]),
    (M, "horse"): (["Lives in Plains and Savannas. Tame it by riding it until it stops throwing you off, then put a Saddle on it to steer it; Horse Armor protects it. It steps up two blocks without jumping, swims with you on its back and can carry two players."], ["food", "equine", "breeds_alone", "lifespan.very_long"]),
    (M, "iron_golem"): ([
        "Build one with four Iron Blocks and a Carved Pumpkin, and Villagers living together call one now and then, more often when in danger. Some are caged in Pillager Outposts or stand guard in Woodland Mansions and Strongholds.",
        "It protects Villagers and attacks monsters, but turns on players who hurt it or the Villagers. It's very tough. It goes back to where it was made, and Villager smiths and Iron Ingots repair it. Some monsters attack it on sight.",
    ], []),
    (M, "llama"): (["Lives in Savanna Plateaus and Windswept Hills. Tame it by riding it until it stops throwing you off: it can't be steered, but it carries a Chest and wears a Carpet. Llamas spit at Wolves and at whoever attacks them, and leading one makes the others nearby follow in a caravan. Some Llamas carry more than others."], ["food", "equine", "breeds_alone", "lifespan.very_long"]),
    (M, "mooshroom"): (["Lives in Mushroom Fields. Milk it with a Bucket, or with a Bowl for Mushroom Stew, but only once in a while. Shear it to get its mushrooms: it turns into a Cow. Catch a baby in a Cage."], ["food", "breeds_alone", "lifespan.long"]),
    (M, "mule"): (["Born when a tamed Horse and a tamed Donkey fall in love near each other. Tame it by riding it until it stops throwing you off, then put a Saddle on it to steer it. Like the Donkey it can carry a Chest, and it swims with you on its back."], ["food", "equine", "lifespan.very_long"]),
    (M, "ocelot"): (["Lives in Jungles. It's shy and runs from players, hunts Chickens and scares away Creepers. Tame it with its food, though it may take a few tries, to make it your pet (see Pets). It slowly heals over time. Catch it in a Cage."], ["food", "breeds"]),
    (M, "panda"): (["Lives in Jungles and Bamboo Jungles. Pandas munch Bamboo, roll around and sneeze, and each one has its own personality: some are lazy, playful, worried or aggressive."], ["food", "breeds_alone"]),
    (M, "parrot"): (["Lives in Jungles and comes in many colors. It copies the sounds of nearby monsters and dances to music. Tame it with its food to make it your pet (see Pets); when two fall in love, one lays a Parrot Egg. It stays on your shoulder while you fly and through short falls: crouch to let it down. It slowly heals over time. Once tamed, you can catch it in a Cage."], ["food", "breeds_alone", "lifespan.very_long"]),
    (M, "pig"): (["Lives in plains, forests, taigas, Groves, jungles, savannas, Swamps and Cherry Groves. Put a Saddle on it to ride it, and steer it with a Carrot on a Stick. Shears take the Saddle back. Catch a baby in a Cage."], ["food", "breeds_alone", "lifespan.medium"]),
    (M, "polar_bear"): (["Lives in Snowy Plains, Ice Spikes and frozen oceans. It leaves you alone unless you hit it or get close to its cubs."], []),
    (M, "pufferfish"): (["Lives in warm and lukewarm oceans. Comes in random sizes. It puffs up when something comes close and poisons whoever touches it. Catch it with a Water Bucket."], []),
    (M, "rabbit"): (["Lives in Deserts, snowy biomes, taigas, many forests, Meadows and Cherry Groves. It hops around, runs from players and eats Carrot crops. Falls barely hurt it. Tame it with a Hay Bale, though it may take a few tries, to make it your pet (see Pets). Catch it in a Cage, or a baby in a Jar."], ["food", "breeds_alone", "lifespan.short"]),
    (M, "salmon"): (["Lives in rivers and cold oceans. It swims in schools and comes in random sizes. Catch it with a Water Bucket."], []),
    (M, "sheep"): (["Lives in most grassy biomes. Shear it for Wool, which grows back as it eats grass, and dye it to get colored Wool. Grown-up and old Sheep give more wool. Catch a baby in a Cage."], ["food", "breeds_alone", "lifespan.long"]),
    (M, "skeleton_horse"): (["Never found alone: lightning during a thunderstorm can be a trap that spawns four Skeleton Horsemen, and their horses are already tame once the riders are dead. The fastest mount, and it swims with you on its back."], ["equine"]),
    (M, "sniffer"): (["Only hatches from Sniffer Eggs, found by brushing Suspicious Sand in Warm Ocean Ruins and Jungle Temples. It sniffs the ground and digs up ancient seeds from Grass and Dirt."], ["food", "breeds_alone"]),
    (M, "snow_golem"): (["Build one with two Snow Blocks and a Carved Pumpkin. It throws snowballs at monsters and leaves a trail of snow, but melts in warm biomes and in the rain. Its snowballs deal damage and freeze what they hit. It climbs ladders and is healed by snowballs. Name it after a player: if a Witch kills it, it drops that player's head."], []),
    (M, "squid"): (["Lives in rivers and oceans. Comes in random sizes. It squirts ink when hurt and drops Ink Sacs."], []),
    (M, "tadpole"): (["Hatches from the Frogspawn that Frogs lay in water, and grows up into a Frog whose kind depends on the climate. Catch it with a Water Bucket: on land it dries out."], []),
    (M, "trader_llama"): (["Comes with the Wandering Trader and spits at whoever attacks him. Some carry more than others."], ["food", "equine", "lifespan.very_long"]),
    (M, "tropical_fish"): (["Lives in warm oceans, Lush Caves and Mangrove Swamps. It comes in random sizes and in many patterns and colors. Catch it with a Water Bucket."], []),
    (M, "turtle"): (["Lives on Beaches. It always goes back to the beach where it hatched to lay its eggs, which hatch at night and break if mobs step on them. Babies drop a Scute as they grow up, as a block you can place and stack."], ["food", "breeds_alone"]),
    (M, "villager"): ([
        "Villages are abandoned: Villagers only come from curing Zombie Villagers, apart from a few prisoners in Strongholds, Woodland Mansions and Igloos.",
        "Each takes a job from a job site block nearby, like a Lectern or a Composter, which decides what it sells. They only sell, each trade for one Emerald. Prices go up with use and don't come back down, stock is restocked once a day, only if they slept in a bed the night before, and they keep their trades if they lose their job site. They follow you while you hold an Emerald.",
        "They eat to heal, call Iron Golems now and then, more often when in danger, and smiths repair Iron Golems. They only fight back against players they really dislike.",
    ], []),
    (M, "wandering_trader"): (["Shows up near players now and then, with Trader Llamas, and leaves after a while. Sells plants, seeds and explorer maps, abandoned villages included, for one Emerald each, and buys a few items, like Music Discs, Hay Bales and Milk Buckets, for one Emerald."], []),
    (M, "wolf"): (["Lives in forests, taigas and groves. Tame a wild Wolf with a Bone: tamed Wolves are your pets (see Pets) and fight whatever you attack or attacks you, and Wolf Armor protects them. Wolves slowly heal over time, and tamed ones run to catch up with you. Pet one by crouching and right-clicking with an empty hand. Wolves told to stay for a while lie down. Wild Wolves hunt Sheep, Rabbits, Deer and Moles, and dig Moles out of the ground."], ["food", "breeds_alone", "lifespan.very_long"]),
    (M, "zombie_horse"): (["Roams Plains, Snowy Plains and Savannas at night and in their caves, but it's rare. It comes with a Zombie riding it and burns in sunlight unless it wears Horse Armor, which wears out instead. Without its rider it can be tamed by riding it and steered with a Saddle, but it can't breed. One under Weakness fed a Golden Carrot slowly turns into a Horse. Tougher but slower than a Horse; it swims with you on its back."], ["food", "equine"]),
}

# Vibrant Parrots turns most freshly spawned Parrots (natural spawns, spawners, eggs) into its own vibrantparrots:parrot
# with its other colors, which Field Guide lists as a separate mob (its colors are its variants). In game it's also
# called Parrot, so it gets the same page. The pack adds it to ISO's parrot, breeding and lifespan tags.
PAGES[("vibrantparrots", "parrot")] = PAGES[(M, "parrot")]

HINTS = {
    (M, "bee"): "Comes from Bee Nests on trees and from Beehives.",
    (M, "cat"): "Shows up in villages built by players, when they have enough beds. A black Cat lives in Swamp Huts.",
    (M, "iron_golem"): "Build one with four Iron Blocks and a Carved Pumpkin, or find one in Pillager Outposts, Woodland Mansions and Strongholds.",
    (M, "skeleton_horse"): "Lightning during a thunderstorm can be a trap that spawns four Skeleton Horsemen.",
    (M, "tadpole"): "Hatches from the Frogspawn that Frogs lay in water.",
    (M, "trader_llama"): "Comes with the Wandering Trader.",
    (M, "villager"): "Only comes from curing Zombie Villagers, apart from a few prisoners in Strongholds, Woodland Mansions and Igloos.",
    (M, "zombie_horse"): "Roams Plains, Snowy Plains and Savannas at night, but it's rare.",
}
