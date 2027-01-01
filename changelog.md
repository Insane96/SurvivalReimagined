# Upcoming
* Added Hold My Items
* Killer POV's replay now lasts 7 seconds (was 5) and no longer shows the score
* Updated Mods
  * Blur+ 6.3.1 -> 6.4.1
  * Collective 9.11 -> 9.13
  * InsaneSurvivalOverhaul 5.19.1.1 -> 5.19.1.2
    * Fixed Blindness and Darkness not reducing visibility in the Nether
  * Moonlight 3.9.12 -> 3.9.14
  * Quark 4.1-491 -> 4.1-492
  * Streams Reflowing 3.0.0-pre380 -> 3.0.0-pre383
    * In new worlds, waterfalls drop over mossy rocks, with boulders in the pool below and the cliff curving around them
    * In new worlds, rapids, plunge pools and stream junctions have rockier beds
    * In new worlds, stream banks are smoother on steep land, with fewer pillars and less water spilling out, and streams have fewer long straight stretches
    * In new worlds, river valleys no longer cut into cave biomes
    * River banks keep their grass on steps instead of showing dirt
    * The world loading screen now shows what is being planned

# 4.18.0
* Chains, Ropes and other cables stretched between posts are now solid: they can be walked on (slowly) and what hangs from them has a hitbox
* Removed Ancient Trees and Ancient Fruit, as their only use was giving experience, which is disabled
* Removed the Unenchanter, Globe and Road Sign advancements, which couldn't be obtained
* Adventure Dungeons and Field Guide advancements are now in the Adventure tab and Moog's Nether Structures advancements in the Nether tab, and some of them were removed:
  * Adventure Dungeons keeps Storyteller (find any of its dungeons or ruins) and Adventure Only Begins (find all of them)
  * Field Guide keeps Aha!, You Can't See Me and Living Encyclopedia. Staring Contest was removed, as it was also granted by killing an Enderman
  * Moog's Nether Structures loses Bone to be wild and Hoard to please
* Incendium's biomes now show their names instead of the translation key
* Items shared in chat (Shift + Chat key while hovering an item) now use Quark's sharing instead of Bits and Balance's, which didn't work correctly
* Reworked the music
  * Biomes with their own music now play tracks heard only in similar biomes about half of the time, and tracks shared by the whole dimension the other half
  * Warped and Inverted Forests now have music
* Updated Mods
  * Amendments 2.3.7 -> 2.3.8
    * Water dripping into a Cauldron with a potion now dilutes it
    * Dispensers can take Lava out of Cauldrons with an empty Bucket
    * Dye Bottles give back the Glass Bottle when used on Sheep
    * Text formatting in the Lectern book screen now applies to the selected text
    * Fixed Copper Wall Lanterns not oxidizing or being waxed
    * Fixed a duplication bug and other small issues with Cauldrons
  * Bits and Balance 2.6.0 -> 2.6.1
    * Vertical Slabs, Steps and Vertical Steps can no longer be placed inside mobs and players
    * Fixed Steps being rotated wrong when placed against the edge of another Step
  * Chat Heads 0.15.7 -> 0.15.9
  * Collective 9.8 -> 9.11
  * Enhanced AI 4.3.10.0 -> 4.3.11.1
    * Ghasts now find you up to 32 blocks above or below them (was 4)
    * Ghasts now target who attacks them
    * Fixed Ghasts' fireballs missing targets above or below them
    * Fixed Guardians sometimes never releasing their laser and hitting you continuously
  * Every Compat 2.11.65 -> 2.11.66
  * ImmediatelyFast 1.6.15 -> 1.6.16
    * Fixed text sometimes being drawn behind translucent backgrounds
  * InsaneSurvivalOverhaul 5.18.10.0 -> 5.19.1.1
    * Added Flint tools, Dagger, Shield and Repair Kit. Flint equipment is as strong as the Wooden one and replaces it in chests and on mobs
      * Wooden tools, Daggers and Shields can no longer be crafted
      * Golden tools, Daggers and Shields are now forged from the Flint ones
    * The Firestarter is now made with 2 Flint and breaks after a single use
      * Holding a Flint in each hand no longer lights fires
    * Campfires and Soul Campfires now drop themselves when broken
    * Reworked the early game advancements
    * Holding a Lodestone Compass now shows on which axes you're aligned with its Lodestone, from any distance
      * Lodestones can no longer glow
    * A Balanced Diet no longer requires Golden Apples, Enchanted Golden Apples and Golden Carrots
    * Fixed Horse Armor not losing durability and not fitting in the Grindstone
    * Fixed broken Gliders still gliding
    * Fixed items breaking in the "wrong" hand (e.g. a Shield in the main hand) deleting the item in the other hand
    * Fixed Copper equipment recipes not unlocking in the recipe book
  * Kotlin for Forge 5.13.0 -> 5.14.0
  * Modulation 5.0.1 -> 5.0.3
  * Moonlight 3.9.9 -> 3.9.12
  * No Hunger 2.1.1.0 -> 2.1.1.1
    * How Did We Get Here? can now be obtained: Weakness, which replaces Hunger, counts as Hunger for it
  * Progressive Bosses 5.0.1.1-alpha -> 5.0.1.2
    * The Wither now counts for vanilla advancements, so Monsters Hunted can now be obtained
    * Piglins and Piglin Brutes now attack the Wither
    * Parrots now imitate the Wither
    * Bees now get out of beehives destroyed by the Wither instead of being lost
  * Redomesticate 2.2.1 -> 3.0.0
    * Your arrows and other projectiles now pass through your pets
    * Tamed Rabbits can be healed with Hay Bales
    * Fixed pets respawning at their Pet Bed still on fire, poisoned or freezing
  * RuneEnchanting 1.6.14.0 -> 1.6.15.0
    * Enchanting Tables found in structures are now Runic Tables holding 4 to 8 random Runes, curses included
    * Items with Runes now have the name color of enchanted items (e.g. aqua instead of white)
    * Picking a block no longer replaces items with Runes in the hotbar
    * Removed the Enchanter advancement
    * Total Beelocation can now be obtained with the Silk Touch Rune
  * Streams Reflowing 3.0.0-pre218 -> 3.0.0-pre380
    * In new worlds, far fewer pillars, sheer walls and sudden drops beside streams on mountains
    * In new worlds, stream banks are smoother and no longer open deep holes into caves
    * In new worlds, desert streams split into channels between sand bars, and stream canyons in dry rock have ledges and cliffs
  * Supplementaries 4.1.9 -> 4.1.10
  * Tiny Takeover Backport 1.8.4 -> 1.9.0
    * Golden Dandelions now work on Tadpoles, and no longer on Skeleton and Zombie Horses
    * Using a Golden Dandelion now resets the baby's age
    * Fixed baby Bees kept young growing up inside hives, and baby Axolotls when picked up with a Bucket
    * Fixed some baby animals kept young eating food for nothing

# 4.17.3
* Added Killer POV
* Two slabs of different materials can now be placed in the same block (e.g. Oak bottom and Stone top), and each half is mined separately
* Lanterns, Chains, Hanging Signs and Levers can now hang below top slabs
* Fixed Vertical Slabs, Steps and Vertical Steps being invisible and letting you see through walls
* Removed Shadow Drop, as it also drew its shadow on the items shown on Labels
* Removed Name Tag Upgrade, as removing a name with Shears duplicated the Name Tag. Use a blank Name Tag on the mob to remove its name
* Fixed items shared in chat (Shift + Chat key while hovering an item) showing their icon twice
* Updated Mods
  * Enhanced AI 4.3.9.1 -> 4.3.10.0
    * Phantoms now fly through blocks and keep attacking you even under a roof
    * Phantoms no longer grab you and carry you up in the air
    * Fixed players killed while grabbed by a Drowned sometimes appearing on its back after respawning
  * Experience Tweaks 1.1.7.0 -> 1.2.0.0
    * Items renamed in an Anvil can use formatting codes: `&` followed by a code (e.g. `&c` for red, `&l` for bold). Hover the `?` in the Anvil to see all the codes
      * Anvil names can be twice as long, to make room for the codes
  * ModernFix 5.29.1 -> 5.29.2
  * Modulation 5.0.0 -> 5.0.1
  * Moonlight 3.9.7 -> 3.9.9
  * Music Tweaks 2.1.1 -> 2.2.0
  * Quark 4.1-490 -> 4.1-491
    * New textures for Shingles, Jasper, Iron Plates, Iron Rods, Grates, Dirty Glass, Ancient Saplings, Bottled Clouds, Dragon Scales, the Totem of Holding and more
    * Piglins now get angry when you open or break Quark's Nether Brick, Purpur and Prismarine Chests, like the wooden ones
  * Supplementaries 4.1.8 -> 4.1.9
    * Barnacles on shores now generate on underwater cliffs, just below the surface

# 4.17.2
* Hopefully fixed a server crash when a player died or went through a portal near an Evoker or a Shulker
  * Shulker Bullets no longer disappear when their Shulker dies: they stop following you and fall
* EMI groups more item families into one expandable entry: Drawers, Chests, Bookshelves, Ladders, Posts, Hollow Logs, Hedges, Shelves, Steps, Vertical Slabs, Flags, Presents, Sconces, Daggers, Arrows and more
* Updated Mods
  * InsaneLib 2.5.10.1 -> 2.5.11.0
  * InsaneSurvivalOverhaul 5.18.9.0 -> 5.18.10.0
    * EMI can now fill the Anvil with the ingredients of anvil recipes ("+" button), and shows the ones you can make in the Craftables sidebar while the Anvil is open
    * Further lowered the material cost of villager trades
      * Iron and Gold costs are lower (e.g. Iron Chestplate 21 -> 18 Iron Nuggets, Iron and Golden Shield 10 -> 9 Nuggets, Anvil 9 -> 7 Iron Ingots)
      * Diamond costs are lower (e.g. Diamond Leggings 4 -> 3 Diamonds)
      * The Red Merchant's Bombs, Cannons and Cannonballs cost fewer Iron Nuggets
    * Fixed some Copper equipment having 4 Rune sockets instead of 5
  * Modulation 4.5.6 -> 5.0.0
  * RuneEnchanting 1.6.12.1 -> 1.6.14.0
    * The Invulnerability Rune is now called I-Framed
    * Wooden equipment can now have 2 curses, like Leather
    * Lowered Sprinty's sprint speed bonus (+20% -> +15%) and Zippy's movement speed bonus (+15% -> +10%)
  * Snappy Blocks 1.0.1 -> 1.1.1
    * Crafting Tables now animate when placed and broken

# 4.17.1
* Replaced Hang Glider with Reliable Gliders
  * The Glider opens by itself when you fall from a high place while holding it, and has the same glide ratio as the Hang Glider, but is slower
  * You can't use the hand holding it while gliding
  * It lasts as long as the Hang Glider in flight (about a minute and a half) and is cheaper: 3 Phantom Membranes, 3 Leather and 3 Sticks, no Iron
  * The "Catch the Wind" advancement is now in the Adventure tab, after "Sweet Dreams"
  * Hang Gliders no longer work: craft them to turn them into a Glider (take the Runes off first, or they are lost). Glider Wings and Frameworks give back their materials. Hang Glider will be removed in a future version, along with any Hang Gliders not converted

# 4.17.0
* Added Better Cloud Shadows
* Added Modulation
* Added Music Tweaks
* Added Reconnectible Chains
* Added Redomesticate
* Added Reliable EMI
* Added Shadow Drop
* Removed Passable Foliage, Modulation now makes leaves passable
* Replaced Better Advancements with Reliable Advancements
  * Advancement tabs are rearranged to fit the screen better: compact, wider than tall and with short links, growing from the middle instead of from the left
* Vertical slabs are now Bits and Balance's, replacing Quark's: every slab has one (Wool, Concrete and Terracotta included), crafted from 1 slab in the inventory
  * Added Bits and Balance's steps and vertical steps: 2 slabs side by side make 4 steps
  * Quark's old vertical slabs (and Every Compat's), including those already placed once broken, are a different block and don't stack with the new ones: craft them back into slabs, then into the new vertical slabs
* Updated Mods
  * Collective 9.7 -> 9.8
  * InsaneSurvivalOverhaul 5.18.8.0 -> 5.18.9.0
    * Zombie Villagers no longer have a job: once cured they take one from any free job site. Villagers killed by Zombies lose their job and trades
    * Cured Villagers now recover after their first night's sleep in a bed, instead of after a day, and are no longer slowed
      * Trying to trade with a Villager that's still recovering tells you it needs to sleep
    * Villagers now restock only if they slept in a bed the night before
    * Villagers need less experience to level up (-40%), and trades that can be used only once or twice per restock give more experience
    * Lowered the material cost of villager trades
      * Copper equipment and items now cost only the Emerald
      * Iron and Gold costs are less than half (e.g. Iron Chestplate 54 -> 21 Iron Nuggets, Iron Shield 27 -> 10 Iron Nuggets)
      * Diamond costs are lower (e.g. Diamond Chestplate 6 -> 4 Diamonds, Diamond Shield 3 -> 2 Diamonds)
      * The Red Merchant's Bombs, Cannons and Cannonballs now cost Iron Nuggets, less than half of the Iron they cost before
    * Villagers can now gift copper equipment to the Hero of the Village
    * Teleporting with a Void Pearl now deals 1 damage (was 5)
    * Fixed Solanum Neorossii and Cyan Flowers not being transparent in Flower Pots, and Solanum Neorossii's name
  * ModernFix 5.29.0 -> 5.29.1
  * RuneEnchanting 1.6.12.0 -> 1.6.12.1
    * Rune tooltips now also show the Brush, Flint and Steel, Carrot on a Stick and Warped Fungus on a Stick among the items they can be applied to
    * Fixed Reach on the chestplate stopping working after switching away from a held item with Reach: Reach on the held item and on the chestplate now stack
  * Shields+ 2.3.1.3 -> 2.5.0.0
    * Shields no longer have a limit on how long they can stay lifted, and no longer go on a cooldown that depends on how long they were lifted
      * Lowering a shield now puts it on a short cooldown, so it can't be spammed to parry every hit
    * Lifting a shield and keeping it lifted now makes you tired and uses up the healing of food, a bit more than attacking
  * Streams Reflowing 2.17.5 -> 3.0.0-pre218
    * Streams in newly generated land look more natural: curved beds, deep pools and shallow riffles at bends, banks that slope back to the land, a width that changes along the stream, and wide slow streams can split in two
    * Streams are narrower by default
    * Stream banks now have rocks, fallen logs, driftwood, flowers and more, and deserts have rare oases with palms
    * Waterfalls land in a pool, and high ones over stone have an alcove behind the water
    * Streams and lakes freeze in cold biomes, waterfalls included, and fish spawn in them at any height
    * Fixed streams floating above the ground, holes at chunk borders and seams in their ice
    * Worlds that already have streams keep their shape

# 4.16.1
* Obsidian Pressure Plates now need Redstone, like the others, and are crafted 2 at a time
* Fixed Saddles, Leads and Lodestones having two identical recipes
* Bundles can no longer be crafted with Leather, only with Cloth
* Gold Bars, Gold Doors and Gold Trapdoors can now be recycled in the Blast Furnace
* Removed Supplementaries' Gold Bars, a copy of Quark's (the ones found in Nether Fortresses)
* Updated Mods
  * Carry On 2.2.7 -> 2.2.8
  * Collective 9.5 -> 9.7
  * FWA 1.3.17 -> 1.3.19
  * Having a Blast 0.2.18 -> 1.0.0
  * InsaneSurvivalOverhaul 5.18.6.0 -> 5.18.8.0
    * Removed the Glow Block, Lodestones can glow instead
      * Use Glow Berries on a Lodestone to make it glow: it's outlined through walls like glowing mobs, even from far away
      * It keeps glowing when broken, a Water Bottle washes the glow off
      * Looking at a glowing Lodestone still shows on which axes you're aligned with it
      * Glow Blocks already in the world become glowing Lodestones
    * Nether Pouches are now immune to fire and lava when dropped
    * Blocks in the Nether are faster to break (hardness x1.25 instead of x1.5)
    * Blocks can now be used while holding a broken item (e.g. opening chests), instead of using the item in the off hand
    * The Firestarter now breaks when it runs out of durability, instead of staying broken at 1 durability
    * The mod's EMI info pages can now all be hidden from its client config
    * Fixed Bone Meal never growing the upper half of Flax
    * Fixed the half absorption icon of mounts being shown on the wrong side
  * ModernFix 5.28.0 -> 5.29.0
  * Moonlight 3.9.6 -> 3.9.7
  * RuneEnchanting 1.6.11.0 -> 1.6.12.0
    * Lowered Vibration Detection range (16 -> 12 blocks)
    * Fire Guardian cooldown increased (45s -> 90s)
      * The cooldown is now shown as a Fire Guardian Cooldown effect, that can't be removed with milk. It's on the wearer instead of the item, so changing chestplate no longer resets it
    * Explosive and Curse of Explosion now give the Primed effect, showing how long until the entity explodes. It can't be removed with milk
    * Runes no longer work in spectator mode (e.g. Vibration Detection, Magnetic, Double Jump)
  * Snappy Blocks 0.0.96 -> 1.0.1
    * Fixed blocks slightly changing color or brightness while being placed or broken, e.g. plants at biome borders, stairs and walls in corners

# 4.16.0
* Increased Tropical Stew nutrition
* Stools can now be colored from any color
* Leaders no longer panic when on fire
* Drowned no longer grab players to drag them underwater
* Ropes no longer break when hit by arrows
* Fixed TNT and other blocks being duplicated with pistons, Tripwire Hooks being duplicated and huge mushrooms replacing blocks when growing
* Cranks can now be broken faster with a Pickaxe and Item Shelves with an Axe
* Removed Spawners from Philip's Ruins' surface ruins exposed to sunlight, including the ones with stronger glowing Zombies
* Cheaper wooden Trapdoors: 4 Planks (2x2) now make 8 (was 6 Planks for 2)
  * They burn for less in Furnaces
* The Crafting Table is now crafted with 4 wooden slabs, of any wood
* Iron Bars are now crafted with Iron Nuggets instead of Iron Ingots, giving 2
* Shingles are now crafted with 3 Terracotta in a row, giving 3
* Pale Moss Carpets are now crafted with 3 Pale Moss Blocks in a row, giving 12 (was 2 for 3), like Moss Carpets
* Removed the "Two by Two" advancement, as most animals can't be bred by hand
* Updated Mods
  * Ambient Sounds 6.4.0 -> 6.4.1
    * Fixed a crash when entering the Nether
  * Carry On 2.2.6.13 -> 2.2.7
    * Taking any damage (falls and fire included) now makes you drop the block you're carrying, attacking no longer does
    * A dropped block with no space to be placed becomes an item instead of replacing another block
    * Blocks like stairs are placed according to where you click
    * Carried blocks are shown as they are (e.g. unlit Campfires no longer look lit), and Brewing Stands are no longer invisible
    * Fixed carried blocks being lost when placed outside the build height
    * Fixed the hotbar selection jumping back after pressing Shift + number
  * Collective 9.3 -> 9.5
  * Enhanced AI 4.3.9.0 -> 4.3.9.1
    * Fixed a rare server crash with dying Creepers
  * Every Compat 2.11.64 -> 2.11.65
  * InsaneSurvivalOverhaul 5.18.2.0 -> 5.18.6.0
    * Slabs and stairs can now be crafted in the inventory, mods' ones included: 2 blocks side by side make 4 slabs, 3 blocks in a corner make 3 stairs (was 6 blocks for 4)
    * Carpets and Moss Carpets are now crafted with 3 blocks in a row, giving 12 (was 2 blocks for 8)
    * 3 Snow Blocks now make 12 layers of Snow (was 6)
    * Chickens can no longer be bred, new ones only hatch from Eggs
      * Feeding them now makes them lay Eggs faster for a while
      * They lay Eggs slower when there are more than 5 Chickens nearby
    * Lodestone Compasses can now be cloned by crafting them with blank Compasses, like maps
    * Phantoms that come for tired players are reworked: the more tired you are past Tired I, the more likely they come (always from Tired V), the more of them and the more likely they are bigger
    * Golden tools and weapons have less durability (64, Axe 51), and so does Golden Armor (Helmet / Chestplate / Leggings / Boots 33 / 48 / 45 / 39)
    * Renamed the Tired X advancement to "Go TF to sleep"
    * Repairing an item with Repair Kits now plays a sound
    * Pressing Enter no longer applies the highlighted command suggestion
  * MezzConfig 0.7.5 -> 0.7.6
  * Moog's Nether Structures 3.2.1 -> 3.2.2
  * RuneEnchanting 1.6.10.0 -> 1.6.11.0
    * Protection runes have been reworked: each one now divides the damage by 1.7 (Feather Falling by 4) for each piece of equipment that has it, with no cap (from -30% each, Feather Falling -75%, up to -80% combined)
      * E.g. with Melee Protection on 1 / 2 / 3 / 4 pieces you take 59% / 35% / 20% / 12% of the damage
      * When more protection runes reduce the same damage (e.g. Environmental and Projectile Protection against fireballs), only the strongest one counts
  * Supplementaries 4.1.7 -> 4.1.8

# 4.15.1
* Removed Continents
  * In worlds created with it, unexplored chunks generate vanilla land again, leaving cliffs and cut-off oceans at the edge of the explored area
* 1 block in the Nether is now 3 blocks in the Overworld (was 2)
  * In existing worlds, Nether Portals built before may now lead to different places
  * The "Subspace Bubble" advancement now requires travelling 3 km in the Overworld instead of 7 km
* Updated Mods
  * Ambient Sounds 6.3.12 -> 6.4.0
    * Sulfur Caves have their own ambient sound
    * Jungles no longer play the kookaburra call
  * Amendments 2.3.6 -> 2.3.7
    * Mobs that despawn now only drop the items they picked up, not the equipment they spawned with
  * Arrow In The Knee 1.2.2 -> 1.3.0
    * Arrows stuck in big mobs, like Ghasts, are no longer drawn bigger
  * Boatload 6.1.3 -> 6.1.4
    * Fixed an error when naming Boats with Chests
  * Collective 9.1 -> 9.3
  * CreativeCore 2.13.58 -> 2.13.59
  * Cupboard 4.2 -> 4.4
  * Field Guide 1.27.3 -> 1.27.6
  * FWA 1.3.15-patch.2 -> 1.3.17
    * Fixed some visual glitches in block animations
  * InsaneSurvivalOverhaul 5.18.1.1 -> 5.18.2.0
    * Daggers are held by the handle again
  * MezzConfig 0.7.4 -> 0.7.5
  * Snappy Blocks 0.0.95 -> 0.0.96
  * Supplementaries 4.1.6 -> 4.1.7
  * Weaker Spiderwebs 4.0 -> 4.1
    * Cobwebs now also break when you are only partly inside them

# 4.15.0
* Added Continents
  * A new world is recommended: in existing worlds only unexplored chunks change, leaving cliffs and cut-off oceans at the edge of the explored area
* Removed Antique Atlas
  * Antique Atlases disappear from existing worlds
* Removed the spear advancement, as spears are disabled
* Copper Horse Armor can be crafted with 6 Copper Ingots around 1 Wool, like the other Horse Armors
* Field Guide and EMI info pages use the Void's names (Voidman, Void Pearl, Void City...), like the rest of the game, and the Corrupted End Crystal and Corrupted Ender Dragon are now Corrupted Void Crystal and Corrupted Dragon
* Reworded a few Field Guide and EMI info pages to describe what things do; the Crate and Pipe pages now explain what they are for
* Enhanced AI Leaders now always hold a weapon: zombies that spawn empty-handed get a sword, dagger, axe or tool, skeletons get one from the same weapons and tools instead of the bow and fight in melee
* Updated Mods
  * Bits and Balance 2.5.11 -> 2.6.0
    * Fixed slabs duplicating, or getting the wrong textures or drops
    * Chunks generate faster
  * Blueprint 8.2.3 -> 8.2.5
  * Boatload 6.1.2 -> 6.1.3
    * Chests, Barrels and Furnaces are now taken out of Boats and Minecarts with a Hoe, instead of a Pickaxe or an Axe
    * Fixed taking a Chest out of a vehicle dropping a Furnace
  * Collective 8.98 -> 9.1
  * Enhanced AI 4.3.8.1 -> 4.3.9.0
    * Angry Creepers drop 4 times as much loot
  * Experience Tweaks 1.1.6.1 -> 1.1.7.0
    * Netherite Ingots repair 75% of the durability in the anvil instead of 50%
    * Anvil repairs in EMI show how much each material repairs and how many are needed below the recipe, instead of in a tooltip
  * FWA 1.3.14 -> 1.3.15-patch.2
    * Better Cauldron, Composter and End Portal Frame animations
    * Fixed some modded doors and trapdoors missing faces while they move
  * InsaneLib 2.5.9.0 -> 2.5.10.1
  * InsaneSurvivalOverhaul 5.17.4.0 -> 5.18.1.1
    * Added Repair Kits for Leather, String, Feather, Phantom Membrane, Turtle Scute, Armadillo Scute, Breeze Rod, Prismarine Shard, Prismarine Crystals and Blaze Powder
    * Copper and Wooden Repair Kits are crafted with Flint instead of an Amethyst Shard
    * Fixed Repair Kits made from tags having odd names (e.g. "Ingots Iron Repair Kit")
    * Leather Horse Armor is crafted with 6 Leather around 1 Wool, and Iron, Golden and Diamond Horse Armor can be crafted the same way
    * The Quartz Block recipe makes 2 blocks
    * Azaleas, Flowering Azaleas, Moss Blocks and Moss Carpets can no longer be composted
    * Shortbows can be repaired with String in an anvil
    * If you are still tired enough after dying, you respawn already Tired, instead of having to get tired again before sleeping
    * Fixed "You start feeling tired" showing up after respawning
    * Daggers have new, shorter textures
  * MezzConfig 0.7.3 -> 0.7.4
  * Particle Rain 4.0.4 -> 4.0.5
    * Fixed rain streaks sliding through blocks and dripping indoors
  * RuneEnchanting 1.6.9.0 -> 1.6.10.0
    * Fire Protection has been merged into Environmental Protection, which now also reduces fire damage by 30%
      * Items with Fire Protection now have Environmental Protection. Runes that are more than once on the same item (e.g. an item that had both) work only once: the other copies are greyed out, don't take Sockets and can always be removed in a Runic Table or with a Grindstone
      * Nether structures' loot now has Environmental Protection among its Runes instead of Fire Protection
    * Breach, Density and Wind Burst now show the Mace among the items they can be applied to
  * Snappy Blocks 0.0.94 -> 0.0.95

# 4.14.0
* Added Nullscape
* Added Structory
* End City chests can also have Iron and Diamond Axes, Hoes and Shields, and always have 1 to 3 loose runes, which favor the End runes like the ones on the chests' equipment
* End City chests no longer have the Stasis book from Supplementaries, which only turned into a random rune
* Updated Mods
  * Blueprint 8.2.2 -> 8.2.3
  * Clayworks 4.0.3 -> 4.0.4
    * Decorated Pots can have a Resin trim
  * Cloth Config 15.0.140 -> 15.0.166
  * Collective 8.94 -> 8.98
  * Drip Sounds 0.6.3 -> 0.6.4
  * Field Guide 1.27.2 -> 1.27.3
  * FWA 1.3.10-patch.1 -> 1.3.14
    * Block animations render faster
  * Having a Blast 0.2.17 -> 0.2.18
  * MidnightLib 1.10.0 -> 1.10.1
  * Moonlight 3.9.5 -> 3.9.6
  * RuneEnchanting 1.6.8.0 -> 1.6.9.0
    * Encased Runes now need 1 Rune, 3 Lapis Blocks and a Diamond (from 2 Runes, 5 Lapis Blocks and 2 Gold Blocks), so a Rune is rerolled 1:1
    * Protection has been replaced by Environmental Protection: -30% damage from drowning, suffocation, cramming, cactus and sweet berry bushes, freezing, lightning, falling blocks (anvils, stalactites, ...) and flying into walls with an Elytra
      * Items with Protection now have Environmental Protection
    * Thorns now always deals back 30% of the damage taken (before armor) to melee attackers, instead of a 35% chance to deal 1-2 damage. It can now only be applied to chestplates, Elytras, horse armor, wolf armor and Nautilus Armor
    * Magnetic can now only be applied to helmets, horse armor, wolf armor and Nautilus Armor
    * Enduring now gives a 60% chance to not consume durability (items last 2.5 times longer), instead of +150% durability
      * Items with Enduring lose the bonus durability: those that have already used more durability than they have without it break the next time they're used
    * Lapis-fueled chance to not consume durability lowered (66.7% -> 60%), items last 2.5 times longer like with Enduring
    * Blood-fueled has been disabled: on items it's shown as a Disabled Rune, which can be removed, and Runes with it can be rerolled into another Rune
    * Runes and Curses on items they can no longer be applied to (e.g. Magnetic on boots) are disabled on that item and shown greyed out: they have no effect, don't take Sockets (Curses don't grant one) and can always be removed in a Runic Table or with a Grindstone
    * Items with Runes found in loot now roll the place's Runes (75%) or any Rune (25%) for each Rune, instead of once for the whole item, so they can mix the two
    * End Cities' Runes now also include Hoppy, Momentum and Zippy
  * Snappy Blocks 0.0.90 -> 0.0.94

# 4.13.2
* Dropped items land with a small hop again, instead of squashing like slime
* Controlify is now configured and can be installed separately
* Updated Mods
  * Ambient Sounds 6.3.11 -> 6.3.12
    * Fixed some rare crashes
  * Collective 8.92 -> 8.94
  * CreativeCore 2.13.57 -> 2.13.58
  * FWA 1.3.10 -> 1.3.10-patch.1
  * InsaneLib 2.5.8.1 -> 2.5.9.0
  * Moog's Nether Structures 3.1.1 -> 3.2.1
    * Added the Crimson Manor, the Crimson Library, the Warped Citadel, the Warped Tower and the Giant Ribcage
    * Added the Hanging Spire, an upside-down tower hanging from the ceilings of the Nether's tallest caverns, guarded by Blazes and Wither Skeletons
    * Runes found in the new structures favor the Nether runes, and the Warped Citadel's vaults can give Shortbows and modded Arrows, like the other arenas
    * Nether chests can hold maps to the Giant Skull, the Train, the Copper Tower, the Nether Tower and the arenas
    * Added advancements for finding its structures
    * Crimson Forest structures also generate in Ash Barrens and Infernal Dunes, Soul Sand Valley ones in Quartz Flats and Weeping Valley
    * Structures sit in the ground more naturally instead of cutting square holes
    * Bridges only generate over lava lakes, spread across the Nether instead of in clusters, and the Nether Tower only stands in lava lakes
  * Moonlight 3.9.4 -> 3.9.5
    * Its config screen also shows the other mods with a config screen
  * Quark 4.1-489 -> 4.1-490
    * Nether Obsidian Spikes have some Crying Obsidian in them, and reach down to the lava sea
    * Fixed the Abacus' count not matching what it shows
    * Fixed Glass Item Frames on ceilings being darker
    * Fixed the Light Gray and Gray Glass Shards looking the same
  * Snappy Blocks 0.0.89 -> 0.0.90
  * Supplementaries 4.1.5 -> 4.1.6

# 4.13.1
* Runes found in all of the Ancient City's chests, pots and suspicious blocks favor Swift Sneak and leggings runes, not only in its main chests
* Runes found in Nether structures (Hellish Trials, Moog's Nether Structures, the Nether Keep, Formations Nether) favor Soul Speed, Fire Protection, Fire Guardian, Fire Surge and Flame in all of their chests, vaults and Trial Spawners, not only in their ominous vaults. Their libraries still have any rune
* Runes found in the Trident Trial Monument and in Philips' Ruins' ocean ruins favor water and fishing runes
* Runes found in the badlands mining bridges favor mining runes, like Mineshafts
* Fixed Tiredness being lowered to Tired I on death: it's now fully kept, as announced in 4.11.2
* Fixed the Fire Guardian rune having a 10 minute cooldown instead of 45 seconds
* Fixed the Electrocution rune discharging on 2 nearby entities instead of 4, as announced in 4.6.0
* Fixed the Knockback rune increasing melee knockback by 80% instead of 50%
* Updated Mods
  * Amendments 2.3.5 -> 2.3.6
  * Blueprint 8.2.1 -> 8.2.2
    * Cherry Boats and Bamboo Rafts can now be crafted with a Copper Chest or an Ender Chest too
    * Fixed trimmed armor items rendering wrong
  * Boatload 6.1.1 -> 6.1.2
    * Sneak right-click a Boat or Minecart with a Chest, Barrel or Furnace to put it in, and with a Pickaxe or an Axe to take it out
      * This replaces Shears on Minecarts, which always gave back a plain Chest and lost the Cushion
    * Boats and Minecarts can carry a Barrel
    * Banners and Cushions can also be put on vehicles in the crafting grid
    * Boats with a Banner show it on their item
    * Boats play the sounds of their wood when placed, hit and broken
    * Fixed some crashes with Vanilla Backport
  * Cirrus 1.4.2 -> 1.4.3
    * Clouds and stars render faster
  * Collective 8.88 -> 8.92
  * Iceberg 1.3.2 -> 1.3.3
    * Fixed a possible crash with stacks of more than 99 items
  * InsaneLib 2.5.7.1 -> 2.5.8.1
    * Slightly improved performance
    * Falling Coconuts break when they land again, so they can spawn Coconut Crabs
  * InsaneSurvivalOverhaul 5.17.2.0 -> 5.17.4.0
    * Using a Rail on another Rail places it at the end of the line, in the direction you're looking (up to 12 blocks away), like Scaffolding, following slopes. Sneak to place it as in vanilla
    * Mobs drop their armor less often (30% instead of 50%) and what they hold more often (70% instead of 50%)
    * Mobs from Trial Spawners now drop their equipment as rarely as those from Spawners (3% armor, 7% held items)
    * Iron tools and weapons last longer (688 durability instead of 588, Axe 550 instead of 470), and so do Shears (178 instead of 138)
  * LambDynamicLights 4.8.11 -> 4.8.12
    * Fixed dynamic lights staying in the world after turning them off
  * MezzConfig 0.7.1 -> 0.7.3
  * Mobs Properties Randomness 6.2.2.0 -> 6.2.2.1
  * Moog's Structure Lib 4.1.0 -> 4.1.1
  * Moonlight 3.9.3 -> 3.9.4
  * RuneEnchanting 1.6.6.0 -> 1.6.8.0
    * Added the Density, Breach and Wind Burst runes for Maces, like the vanilla enchantments. Maces now have 4 sockets and 1 curse socket
    * Diamond and Netherite equipment, Horse Armor and Nautilus Armor now have 3 sockets instead of 4: stronger materials trade runes for stats. Items that already have 4 runes and no curses lose their runes' effects until a rune is removed in the Runic Table
    * Other mods' tools, weapons and armor now get 3 sockets instead of 4
    * Shields, Flint and Steel, Carrots and Warped Fungi on a Stick now have 1 socket and 1 curse socket
    * Elytras now have 4 sockets and 1 curse socket, and accept the chestplate runes and the ones for any armor piece. Absorbing and Curse of Corrosion stop at 1 durability instead of breaking them
    * Earthbend: the tool mines the blocks that don't need a tool at 60% of its speed, instead of as fast as the right one, and mining is 60% slower on every block instead of 65%
    * Experience Bottles found in chests always turn into runes, instead of 40% of the times
    * Runes found in some places favor the place's runes (75% of the times)
      * Mineshafts: mining runes
      * Ancient Cities: Swift Sneak and leggings runes
      * Bastions and Piglin bartering: boots runes
      * Ominous Trial Chambers vaults: Wind Burst, Breach and Density
      * Pillager Outposts: Multishot, Piercing and Quick Charge
      * End Cities: Double Jump, Feather Falling and Gravity Defying
      * Shipwrecks, Underwater Ruins and fishing: water and fishing runes
      * Experience Bottles found in these places turn into the place's runes too
    * Double Jump no longer triggers when pressing jump in a menu or while flying
  * Snappy Blocks 0.0.88 -> 0.0.89
  * Supplementaries 4.1.4 -> 4.1.5
    * The Cage is now a full block with a new look, and the creature inside stands on its floor
    * Fixed some issues with Pulleys
  * Tiny Takeover Backport 1.8.3 -> 1.8.4
    * Fixed the armor of Baby Piglins and Baby Zombified Piglins being too big
  * YUNG's Better Caves 3.1.6 -> 3.1.7

# 4.13.0
* Added Streams Reflowing

# 4.12.4
* Added Storage Drawers Tooltip
* Removed Immersive Gateways
* The Wandering Trader can sell a Desert Ruins Map and maps to the Abandoned Camps of Cherry Groves, Flower Forests, Pale Gardens and Wooded Badlands
* Enabled Supplementaries' Cage, which replaces Vibrant Parrots' Bird Cage. Besides Supplementaries' own list, it catches Parrots of every color, Squirrels, Silverfish, Copper Golems and baby Mooshrooms
  * Field Guide pages say which creatures can be caught in a Cage or a Jar
* Updated Mods
  * Every Compat 2.11.63 -> 2.11.64
  * Field Guide 1.27.1 -> 1.27.2
  * Having a Blast 0.2.13 -> 0.2.17
    * Big explosions no longer stutter with dynamic lights
  * InsaneSurvivalOverhaul 5.17.1.1 -> 5.17.2.0
    * Explorer Maps sold by Cartographers and Wandering Traders keep their name when made with the Cartographer's Quill
    * Use Shears on a Minecart with a Chest, Furnace, Hopper or TNT to take the block back, leaving an empty Minecart on the rails. Items inside are dropped. Added an info page to these Minecarts about it
  * Moonlight 3.9.2 -> 3.9.3
  * Snappy Blocks 0.0.82 -> 0.0.88
    * The cracks on a block being mined now move with it while it shakes or bulges
    * Fixed block crumbs turning black inside blocks lit by a dynamic light, such as a torch held in hand

# 4.12.3
* Removed Max Health Fix, as InsaneLib now does the same
  * Removed Bookshelf and Prickle, as no other mod needs them
* Updated Mods
  * Blueprint 8.2.0 -> 8.2.1
  * Boatload 6.0.2 -> 6.1.1
    * Added Pale Oak and Poplar Boats with Furnace, and Large Pale Oak and Poplar Boats
    * Boats and Minecarts can carry an Ender Chest or a Copper Chest, shown on the vehicle and on its item
    * Right-click a Boat or Minecart with a Cushion to put it on: mobs no longer get in, and Shears take it back
    * Name Tags work on Boats and Minecarts, showing the name on their sides. Dyes and Glow Ink Sacs change the text
    * Boats keep their Banner when broken, and Shears take it off
    * Added an info page to Boats and Minecarts about these features
  * InsaneLib 2.5.6.0 -> 2.5.7.1
  * InsaneSurvivalOverhaul 5.17.1.0 -> 5.17.1.1
    * Double Jump can no longer be used while climbing a Ladder or another climbable block
    * Quark's Beacon Redirection now works on Beacons: Corundum Clusters turn the beam and Tinted Glass makes it more transparent. Added an info page to the Beacon about it
  * RuneEnchanting 1.6.5.0 -> 1.6.6.0
    * Mining with Earthbend is now 65% slower on every block, instead of 50%
    * Sprinty consumes more stamina, and its tooltip shows how much

# 4.12.2
* Disabled Bits and Balance's Potions of Levitation: they couldn't be brewed, as Shulkers drop Shulker Boxes instead of Shulker Shells
* Disabled the Step Up rune. Existing ones are shown as "Disabled Rune": right click with one in hand to turn it into a random rune
* Fixed Maps used on a Cauldron with water consuming the water without becoming Empty Maps
* Updated Mods
  * Amendments 2.3.4 -> 2.3.5
  * Balm 21.0.67 -> 21.0.68
  * InsaneSurvivalOverhaul 5.17.0.0-beta -> 5.17.1.0
    * Removing a layer of snow with a Shovel consumes 1 durability
    * Fixed Creepers not being named in the death message when their explosion kills someone by throwing them against a wall
    * Fixed the info page of Shulker Shells saying that Part Breaker can drop them: it drops Shulker Boxes
  * Moog's Structure Lib 3.4.2 -> 4.1.0
    * Nether structures meant to stay out of lava no longer generate on lava lakes, so there are fewer of them in big lava areas
    * Tall Nether structures no longer break through the bedrock roof or leave holes in it
    * Basalt Deltas and basalt columns no longer eat into the edges of Nether structures
    * Fixed the world freezing while generating some small structures
  * RuneEnchanting 1.6.4.2 -> 1.6.5.0
    * Reworked Earthbend: the tool mines the blocks that don't need a tool as fast as if it was the right one (Efficiency included), but mining is 50% slower on every block
      * Veining, Tunneling, Sunlit and Momentum also work on those blocks
      * It can no longer go on Shears, where it did nothing
    * Lowered the range and strength of Magnetic
    * Vibration Detection no longer makes the wearer glow

# 4.12.1
* Fixed the Low On Fire resource pack still being installed with the modpack, after being removed in 4.12.0-beta
* Updated Mods
  * Progressive Bosses 5.0.1.0-alpha -> 5.0.1.1-alpha
    * Ender Dragon
      * Fixed the first Dragon never appearing if you left the world after entering the End but before getting close to the exit portal. Worlds where it already happened are fixed too
      * Fixed the Dragon not dropping her loot when killed while perched, or if the world was closed while she was dying
      * Fixed the Phantoms summoned with a Corrupted End Crystal dying after 30 seconds even if the crystal was still there
      * Fixed the particles and growls of the angered Dragon missing in multiplayer
      * Corrupted End Crystals are immune to fire, like End Crystals
    * Wither
      * The Wither can no longer go through portals
      * The Wither also charges at nearby players when it has no target
      * Fixed Dispensers not placing Wither Skeleton Skulls to summon the normal Wither
      * Fixed the boss bar showing "Wither" instead of the name of its level until the world was reloaded
    * The minions of Elder Guardians only attack players, and no longer Squids and Axolotls
  * RuneEnchanting 1.6.2.0 -> 1.6.4.2
    * Luck, Telekinesis, Part Breaker and Curse of the Void depend on the weapon that killed the mob, instead of what you're holding when it dies
      * They also work on mobs that die on their own (e.g. from fire or a fall) within 5 seconds of being hit, and on the ones killed by Shatterburst's shards and Explosive's explosions
      * They no longer work on kills not made with a weapon (e.g. Snowballs, TNT or Thorns)
    * Curse of the Void no longer destroys the items of killed players
    * Runes follow the new wetness, which lasts for a while after leaving the water
      * Impaling deals more damage to wet mobs, even if they're no longer in water or rain
      * Curse of Corrosion hurts until you're dry
      * Curse of Undead doesn't set you on fire while wet
    * Charged Jump charges two levels at a time, with a quieter and lower sound
  * Shields+ 2.3.1.2 -> 2.3.1.3
    * Fixed the missing names of Shields with a Banner
    * Fixed the Wooden Shield recipe being unlocked by picking up any item
    * Shields are in the equipment tab of the recipe book
  * Snappy Blocks 0.0.69 -> 0.0.82
    * Dropped items stretch while falling and squash when they land, like slime. The old small hop can be chosen in the settings
    * Added two placing animations to choose from in the settings: Twirl and Drop
    * Flowers, grass and other plants play the placing animation with shaders too, and so do the ones that can be built over (e.g. Short Grass and Ferns)
    * Fixed see-through gaps next to blocks being mined, placed or broken
    * Fixed dark patches around blocks being placed, and block particles turning black when placing a block over them

# 4.12.0-beta
* The huge ore veins marked by Ore Rocks on the surface no longer generate, as ores now form bigger veins in some biomes (InsaneSurvivalOverhaul's default)
* Removed the Low On Fire resource pack: InsaneSurvivalOverhaul now lowers the fire on the screen, and hides it while you're immune to fire
* Fixed stepping up 1.6 blocks instead of 1.1
* Fixed the info page and advancement of Prickly Pears saying that cooked ones cure Wither: only raw ones do
* Updated Mods
  * Amendments 2.3.3 -> 2.3.4
  * Bits and Balance 2.5.10 -> 2.5.11
  * Enhanced AI 4.3.7.0 -> 4.3.8.1
    * Telekinesis also picks up the rune dropped by Leaders
    * Drowned wet the players and mobs they hit, in melee and with Tridents
  * Every Compat 2.11.62 -> 2.11.63
  * Field Guide 1.26.0 -> 1.27.1
    * The health of mobs with half a heart is no longer rounded down
    * Copied pages keep the descriptions you wrote for variants
    * Pressing Esc in a guide opened from the inventory goes back to the inventory
  * Having a Blast 0.2.12 -> 0.2.13
  * InsaneLib 2.5.3.1 -> 2.5.6.0
    * Players and mobs drip water for 5 seconds after touching water, rain or being hit by a Splash or Lingering Water Bottle
    * The config screen of Insane96's mods shows each feature in a single row, with the button to enable or disable it next to its options
  * InsaneSurvivalOverhaul 5.16.11.0 -> 5.17.0.0-beta
    * Ores form bigger veins, with twice the ore, in some biomes: iron in Taigas and Lush Caves, coal in Deserts, copper in Savannas, diamonds in Jungles, lapis in Plains and Meadows, redstone in Oceans
      * Diamonds are around 75% rarer, 50% in Jungles
      * Added advancements for collecting 64 of each ore, which tell where to find it
    * Added the Sextant (Spyglass, Iron Ingot and Gold Nugget), which tells the biome you're in when used. Just by carrying it, the biome is shown in the HUD
    * Wet players and mobs that catch fire put it out and dry. Wet mobs don't burn in sunlight and wet Spiders can't climb
    * Spiders can't climb Glazed Terracotta: a single row in a wall is enough to stop them
    * You can grab a ledge in mid-air: jump against a wall to climb it, up to 2 blocks high (fences and walls included), unless you're falling from high enough to get hurt. Climbing ledges is faster when sprinting and slower when sneaking or slowed down
    * Minecarts
      * Minecarts move at the same speed whether they're empty, full or carrying someone (except Furnace Minecarts). With someone in them they're faster on Powered Rails, and the others travel much farther without them
      * Furnace Minecarts accept any furnace fuel and hold more of it. The better the fuel, the longer it lasts
      * Fixed fast minecarts going back on slopes, stopping at curves with blocks around them and sometimes derailing. Golden Powered Rails can be used on slopes
    * Note Blocks
      * They play as long as any of their sides is free, not only the top one, and when something lands on them
      * Sneak while tuning one with empty hands to go back to the previous note, or use Sticks on it to pick an exact note (1 Stick is the lowest, 25 the highest, not consumed)
      * Tuning or punching one shows its note and instrument above the hotbar
    * Cacti no longer break next to other blocks, destroy items and experience, or hurt if you wear a chestplate (boots when standing on them). Farms that rely on Cacti breaking no longer work
    * Sneaking no longer avoids the effects of walking on blocks: Magma Blocks hurt, Turtle Eggs can break and Slime Blocks slow you down
    * Breaking a double slab while sneaking only breaks the half you're looking at
    * Using a Shovel on snow removes one layer at a time, without consuming durability
    * Water and Powder Snow poured into Cauldrons evaporate in the Nether
    * Thrown Ender Pearls break after 30 seconds or when nobody is near them, so they can't be kept floating to teleport later
    * Thrown Tridents toggle the Levers they hit
    * Arrows are slowed down much less by water
    * Splash Potions of Invisibility also make Item Frames, Armor Stands, Minecarts, Boats and other objects invisible, until they get wet
    * Shears take the Saddle back from Pigs and Striders
    * Dropped items blink during their last 10 seconds before despawning
    * Mobs that turn into another mob keep their Name Tag and drop it on death
    * Telekinesis also picks up Name Tags and the arrows stuck in mobs
    * The HUD also shows the info of items inside Pouches
    * Mob loot
      * Blazes drop 1-2 Blaze Rods instead of 1, and Boggeds 1-2 Arrows and Bones instead of 0-2
      * Wither Skeletons drop their skull less often (10% instead of 15%)
      * Zombies no longer drop Iron Ingots
      * Looting increases the chance to get Spider Eyes and Magma Cream, instead of their amount
      * Snow Golems no longer drop less if not killed by a player
    * Ghasts outside the Nether scream, and Silverfish make a sound when they move
    * Visual changes
      * Shields with a Banner show its patterns in full resolution
      * Creepers take the color of the leaves of their biome
      * Ghasts swell up while charging a fireball, and are no longer drawn slightly smaller than in vanilla
      * Night Vision no longer brightens the fog
      * Bubble columns pop at the surface of the water, End Portals show their sides when exposed and the particles of breaking items have the item's color
    * Interface changes
      * Chat messages support markdown (`**bold**`, `*italic*`, `~underline~`, `~~strikethrough~~`) and clickable links
      * Pressing Enter applies the highlighted command suggestion, right clicking a text field clears it, and you can paste multiple lines in a Sign or copy them all with Ctrl+Shift+C
      * Bee Nests and Beehives show how many bees they contain
      * Effects above level X show their level in the inventory
      * You can open inventories while standing in a Nether Portal
    * Fixed the max health gained with Crystal Hearts or lost on death being reset when coming back from the End or leaving the game at the death screen
    * Fixed the Ender Dragon no longer hurting and pushing away players that touch it after being hit by an arrow
    * Fixed Iron Golems not dropping Iron Ingots when killed by a player with arrows or Tridents
    * Fixed Bone Meal being wasted on plants that can't grow, like fully grown Cacti and Sugar Canes
    * Fixed Bundles' tooltip not counting the increased stack sizes
  * Mobs Properties Randomness 6.2.1.0 -> 6.2.2.0
  * RuneEnchanting 1.6.1.0 -> 1.6.2.0
    * Enduring increases durability by 150% instead of 200%
    * Telekinesis picks up items like when walking over them, so they can go into Quivers and Shulker Boxes with auto pickup. Items that don't fit in the inventory are dropped at your feet
    * The Runic Table always shows the description of runes, without holding Shift
    * Unknown Curses have a description that tells how to discover them
    * Soulbound and Sweeping Edge, disabled in this pack, are shown as "Disabled Rune". Right click with one in hand to turn it into a random rune
    * Fixed Telekinesis deleting the drops of mobs killed by your arrows if you died in the meantime
    * Fixed Charged Jump playing its sound only for the first charge
    * Fixed Momentum's sound still not playing when reaching its maximum level
  * Shields+ 2.3.1.1 -> 2.3.1.2
    * Fixed Banners flickering on Shields with runes

# 4.11.2
* Monsters spot you from at least 32 blocks away instead of 24 (up to 48), Enhanced AI's default
* Armor no longer lowers your max stamina and stamina regeneration
* Piglins and Zombified Piglins no longer spawn with Golden Spears, as Spears are disabled
* Ghostly after respawning lasts 2 minutes instead of 2 and a half
* Copper Horse Armor and Copper Nautilus Armor have 5 rune sockets instead of 4, like Copper Armor
* Replaced Map Atlases with Antique Atlas
  * Atlases from Map Atlases disappear from existing worlds
  * Added UnionLib, needed by Antique Atlas
* Updated Mods
  * Amendments 2.3.2 -> 2.3.3
    * The experimental settings warning no longer shows up when loading a world
  * Bits and Balance 2.5.9 -> 2.5.10
  * CreativeCore 2.13.56 -> 2.13.57
  * Enhanced AI 4.3.6.0 -> 4.3.7.0
    * Fixed not being able to hit a Phantom carrying you to make it let go
    * Mobs no longer get stuck walking into Pointed Dripstone, but can still jump on top of it
    * Mobs only walk over rails when chasing a target, otherwise they avoid them
    * Mobs lose track of you when you move out of their reduced sight range (e.g. while invisible or sneaking)
  * Having a Blast 0.2.10 -> 0.2.12
    * Lit TNT plays a cartoon fuse: it hops, rattles and swells with a sparkler on top until it explodes
    * Explosions show Minecraft's own cloud instead of the cartoon fireball, and blasted blocks fly less far
  * InsaneSurvivalOverhaul 5.16.10.0 -> 5.16.11.0
    * Copper Tools and Weapons have 5 rune sockets instead of 4, like Copper Armor
    * Golden Daggers have 5 rune sockets and can have 2 curses, and Netherite Daggers can't burn or be blown up as items, like the other equipment of their material
    * The durability lost on death no longer breaks items: they're left at 1 durability instead
    * Tiredness is fully kept on death, instead of being lowered to Tired I
    * Shears with runes can be used to craft Saplings from Leaves
    * Mobs drop fewer of the arrows stuck in them (25% instead of 50%)
    * Golden Carrots found in loot have an 80% chance to be replaced by 4-5 Gold Nuggets each
    * Fixed Saplings and Mangrove Propagules growing at vanilla speed instead of slower
    * Fixed Cave Vines growing slower underground instead of above sea level or under the open sky
  * Moonlight 3.9.0 -> 3.9.2
  * RuneEnchanting 1.6.0.0-beta -> 1.6.1.0
    * Blast, Fire, Melee, Magic and Projectile Protection only reduce the damage of their type: they no longer reduce explosion knockback, burning time, negative effects' duration and how far mobs see you, or increase attack speed
    * Double Jump consumes 4 durability per jump instead of 2% of the boots' durability, and no longer pushes you far forward when sprinting
    * Taking off armor with Healthy and putting it back on gives you back the health it took away, instead of having to regenerate it (not if you die in between)
    * Curses can be removed in the Runic Table even if the item is left with more runes than sockets
    * Charged Jump plays a sound each time the jump charges, higher pitched at each level
    * Fixed not hearing Momentum's sound when reaching its maximum level
  * Shields+ 2.3.1.0 -> 2.3.1.1
    * Fixed Banners not being applicable to Shields
  * Snappy Blocks 0.0.65 -> 0.0.69
    * Block crumbs from breaking, running and falling shrink away instead of blinking out
    * Fixed break chips hanging from the ceiling and spinning when mining under a roof
    * Fixed poof clouds sometimes turning black, e.g. when placing blocks quickly

# 4.11.1
* Prickly Pears drop less: 1, plus a 33% chance of 1 more per level of Fortune when fully grown (was 2-4)
* Re-enabled Storage Drawers' Drawer Key, which locks a Drawer to the items it holds. It is crafted with a Gold Nugget and 2 Gold Ingots, without the Upgrade Template
* Added Footprint Particle
* Added Having a Blast
* Added Popping Leaves
* Added Snappy Blocks
* Updated Mods
  * Amendments 2.3.1 -> 2.3.2
    * Mobs that pick up an item no longer stay forever: after 10 minutes they can despawn again, dropping what they picked up
  * Enhanced AI 4.3.5.0 -> 4.3.6.0
    * Villagers and Wandering Traders can be carried in Boats and Minecarts again, instead of breaking them
    * Slimes and Magma Cubes jump less often
    * Animals fleeing from players no longer stop to eat, breed or wander around
    * Mobs no longer keep running away from Creepers and TNT that already exploded
    * Fixed Fishers, Web Throwers and Witches throwing broken projectiles when you're right above or below them
  * Explosion Overhaul 1.0.0.1 -> Explosion Tweaks 1.0.1.0
    * Renamed from Explosion Overhaul
    * Big explosions show a cloud of poof and smoke particles again, instead of the big explosion particle
    * Fixed the Mining Charge exploding like TNT instead of digging a tunnel
  * InsaneSurvivalOverhaul 5.16.9.0 -> 5.16.10.0
    * Hoes and Daggers deal more knockback
    * Copper Armor lasts longer and has 5 rune sockets instead of 4. Copper Horse Armor and Copper Nautilus Armor last longer too
    * Fixed the tools' Mining Speed tooltip sometimes appearing below the runes instead of with the other attributes
    * Fixed climbing a ledge going past its top instead of landing smoothly on it
    * Fixed the "Getting an Upgrade" and "Small traces in stone" advancements unlocking on any inventory change instead of when getting a Hoe or an Iron Nugget
  * Moonlight 3.8.5 -> 3.9.0

# 4.11.0
* Sliding down Supplementaries' Ropes is no longer as fast as free falling: they now work like Ladders
* Added Field Guide
  * Get a spyglass and start scanning (or just kill 'em)
* Removed Naturalist
  * Ecologics' Crab Meat is back: Coconut Crab Claws cook into it on a Campfire or in a Smoker, and it makes Tropical Stew
  * Pigs spawn in forests again, and Cows, Pigs, Sheep and Chickens in savannas and swamps
  * Removed GeckoLib, as no other mod needs it
* Disabled Supplementaries' Skeleton Horse to Zombie Horse conversion, as it needs Rotten Flesh, which isn't in the pack
* Disabled Bits and Balance's Phantom carrying options (double damage, automatic drop, drop on hit), as Phantoms grab players with Enhanced AI
* Dried Ghasts can no longer be crafted: they are found in Nether Fossils and given by Piglins when bartering
* Withers and Ender Dragons have 300 health instead of 500, at every level
* Armored, Summoner and Ultimate Withers have less armor, as ISO's armor formula made it much stronger than intended
* Copper and Netherite Horse Armor and every Nautilus Armor follow ISO's new Horse Armor: they have durability, can be repaired with their material and no longer stack
  * Copper 10 armor and 2 regenerating absorption, Netherite 20 armor with knockback resistance and a slight slowdown. Nautilus Armor has the same stats as the Horse Armor of its material
  * Copper and Netherite Horse Armor now have 4 rune sockets and accept the same runes as the other Horse Armor
  * Nautilus Armor now has rune sockets too (4, Golden 5) and accepts the Horse Armor runes that make sense on a swimming mount: no Frost Walker, Respiration, Depth Strider, Feather Falling, Hoppy, Step Up, Soul Speed or Fire Guardian
* Updated Mods
  * Amendments 2.3.0 -> 2.3.1
    * Fixed a rendering issue with held Torches
  * Ecologics 2.3.11 -> 2.3.12
    * Fixed the inside texture of Spile buckets and flickering inside Spiles
  * Enhanced AI 4.3.3.1 -> 4.3.5.0
    * Phantoms spot players from farther away horizontally, so they no longer keep circling without attacking
    * Not every Phantom can grab you anymore (3 in 4)
    * Not every mob lunges at you anymore (3 in 10)
    * A few Zombies, Husks and Zombie Villagers spawn as Miners outside during full moons
    * Fixed Angry Creepers not dealing more knockback and not breaking more blocks, and Breaching Creepers not breaking more blocks
  * Every Compat 2.11.60 -> 2.11.62
  * Immersive Gateways 0.0.7 -> 0.0.8
    * Gateways no longer generate inside other structures or cut trees in half
    * Fixed the generation of Ice and Jungle Gateways and of waterlogged blocks in their structures
  * InsaneSurvivalOverhaul 5.16.8.0 -> 5.16.9.0
    * You can step up to 1.1 blocks: ledges higher than half a block are climbed like a ladder instead of stepped up instantly
    * Enchanted items and items with Runes can no longer be used in crafting recipes (e.g. an enchanted Bow to craft a Dispenser), smelted or used as fuel. Repairing still works
    * Horse Armor has durability: it wears out when the horse is hurt and can be repaired with its material. It never breaks, but stops protecting at 1 durability until repaired. It no longer stacks
    * Horse Armor has the stats of a full player armor set of its material: Leather 5 armor and 4 regenerating absorption, Golden 9, Iron 12 and 2 regenerating absorption, Diamond 16 with knockback resistance. Iron and Diamond slightly slow down the horse
    * Copper Armor increased from 9 to 10 total armor, Iron from 11 to 12, Netherite from 18 to 20. Chainmail and Iron Armor last longer and a full Iron set slows down your sprint less (-15% instead of -25%)
    * The regenerating absorption of the mount you're riding is shown above its health
    * Animals no longer die of old age: once they become elders they stay elders. Donkeys, Mules and Camels now age too
    * Elder animals are less slow, drop 30% more loot and Wool than young ones instead of double, and fail breeding a bit more often
    * A Poisonous Potato no longer stops an animal's aging, and animals that had stopped start aging again
    * Taming an Ocelot no longer turns it into a Cat
    * Phantoms that come for tired players only attack tired players, more often the most tired
    * The Shortbow has 4 rune sockets instead of 3
    * Honeycombs from sheared Beehives and Bee Nests drop out of the front face
    * EMI can fill Fletching Table recipes from the inventory
    * Fixed elder animals losing their slowness after reloading the world
  * JEI 19.76.1.481 -> 19.76.1.484
  * ModernFix 5.27.27 -> 5.28.0
  * OctoLib 0.6.3.2 -> 0.6.3.3
  * Progressive Bosses 5.0.0.4-alpha -> 5.0.1.0-alpha
    * Corrupted End Crystals are crafted with a Dragon Egg surrounded by 4 End Crystals, giving 4 Corrupted End Crystals
    * Respawning the Ender Dragon with a number of Corrupted End Crystals that doesn't match any Dragon level fails and the crystals drop
    * Elder Guardians from trial spawners no longer get stronger when another Elder Guardian dies nearby, and don't make others stronger
    * Added EMI info pages for some of the mod's blocks and items
  * RuneEnchanting 1.5.5.1 -> 1.6.0.0-beta
    * Tools, weapons and armor now have 4 Rune sockets no matter the material (Golden ones 5), so stronger materials no longer get fewer. Bows, Crossbows, Tridents and other mods' equipment have 4 too, Fishing Rods, Shears and Brushes 3
    * Horse and Wolf Armor follow the same rules as player armor
    * In existing worlds, items with more Runes than their new sockets (e.g. Wooden, Copper, Leather and Golden ones) become overloaded: their Runes stop working until some are removed
    * Leather and Golden equipment can have 2 Curses
    * Curses are discovered in half the time, and most as soon as their effect shows up (e.g. Curse of Teleport when it teleports you, Curse of Hop when you jump)
    * The Runic Table shows the Runes already on the item grayed out
    * Veining and Tunneling work with Shears on any block they break faster (e.g. Leaves, Wool, Vines), not only Cobwebs
    * Added EMI info pages for the mod's items
    * Fixed the bow drawing animation not following Quick Charge and Curse of Slow Charge
    * Fixed bows and crossbows with Multishot not using the arrows in a Quiver
  * Vibrant Parrots v21.1.1 -> v21.1.4
    * Fixed tamed Parrots sometimes changing color when getting off a player's shoulder
    * Only newly spawned Parrots can get one of the new colors, no longer Parrots already in the world when they are loaded

# 4.10.4
* Fixed a crash when hovering over items in the inventory
* Updated Mods
  * Sodium 0.8.14-beta.2 -> 0.8.13 (downgraded, the new version crashed with Legendary Tooltips)

# 4.10.3
* Re-enabled Storage Drawers' Compacting Drawers, also in their Half and Framed versions
* Supplementaries' Blast Armor Trim can now be fished as treasure, as Galleons, its only source, are disabled
* Added EMI info pages for most of the items and blocks, and an advancement, given when joining the world, that points to them
* Naturalist's Fat and Tooth now have a use: Fat can replace Honeycomb to craft Candles, and a Tooth crafts 2 Bone Meal
* Disabled Quark's Parrot Eggs, as Vibrant Parrots already has its own: tamed Parrots bred with seeds lay an egg of their color
* Falling Snow layers no longer damage the entities they fall on
* Fixed crawling (C) standing back up immediately: it now uses Bits and Balance's crawl instead of Personality's
* Fixed foods at the saturation threshold (e.g. Cooked Prickly Pear) healing instantly instead of over time
* Reduced Prickly Pear nutrition (2.1 -> 0.9 health) and Cooked Prickly Pear nutrition (5 -> 4 health over time)
* Renamed Curse of the Void to Curse of Teleport
* Supplementaries' Wrench is now a weapon that accepts weapon runes
* Stone and Deepslate can no longer be cut into Cobblestone and Cobbled Deepslate in the Stonecutter, as with the new reversible stonecutting they could be cut back, skipping smelting
* Updated Mods
  * CreativeCore 2.13.55 -> 2.13.56
  * FWA 1.3.8 -> 1.3.10
    * Fixed Doors, Trapdoors and Fence Gates playing their opening animation when placed already open or pushed by a Piston
  * InsaneSurvivalOverhaul 5.16.6.0-beta -> 5.16.8.0
    * Full blocks of the same family can be cut back and into each other in the Stonecutter (e.g. Stone Bricks and Chiseled Stone Bricks into Stone). Cracked and smooth blocks are excluded, so smelting can't be skipped
    * Fixed Turtle and Armadillo Scute blocks flickering
    * Parrots are tamed and bred only with Melon and Pumpkin Seeds, which are easy to renew
    * Parrots die of old age and, like other animals, can't be bred manually but fall in love on their own, more often when fed
    * Fixed tamed Parrots not regenerating health like other pets
    * Added EMI info pages for more blocks and items (e.g. Glow Block, Ore Rocks, Cloth, Mining Charge)
    * Fixed several advancements (e.g. Charcoal, Copper Tools, Iron Nugget, Use Lodestone) missing from the advancements screen and not showing the toast and chat message
    * Fixed "Spark of Genius" unlocking with Charcoal instead of when holding 2 Flints
  * JEI 19.76.1.478 -> 19.76.1.481
  * Moonlight 3.8.3 -> 3.8.5
  * Quark 4.1-488 -> 4.1-489
    * New textures for Glass Shards and Ambience Discs
    * The Cloud placed by the Bottled Cloud has a new look that changes with the weather and time of day, and a smoother animation
    * Fixed several GUI animations
  * RuneEnchanting 1.5.4.2-beta -> 1.5.5.1
    * Modded tools, weapons and armor that had no sockets now have 2 (e.g. Ecologics' Crab Claw, Supplementaries' Wrench)
    * Melee Protection only reduces player and mob attacks, no longer other damage dealt directly by a mob (e.g. Thorns)
    * Curse of Static Charge also attracts lightning while raining, not only during thunderstorms, but no longer under a roof
    * Curse of Teleport also makes you look in a random direction when it teleports you
    * The mod's sounds have their own subtitles (e.g. "Player double jumps" instead of "Firework launches")
    * Fixed some runes not showing their bonus
    * Fixed True Damage, Life Steal, Executioner and Electrocution applying to any damage dealt directly by the wielder (e.g. Thorns) instead of only melee attacks. They now also need the weapon in the main hand
    * Fixed Vindication releasing the stored damage on any damage dealt directly by the wearer instead of the next melee attack
  * Sawmill 1.9.2 -> 1.9.3
  * Sodium 0.8.13 -> 0.8.14-beta.2
  * Tiny Takeover Backport 1.8.2 -> 1.8.3
    * Fixed Pumpkins, Skulls and other blocks worn on the head showing at the waist of baby Zombies and Piglins
    * Fixed armor with its own model rendering at adult size on baby mobs
  * Zeta 1.1-40 -> 1.1-41

# 4.10.2-beta
* Removed Vintage Animations
* Horses, Donkeys, Mules and Skeleton Horses no longer get Enhanced AI's movement and swim speed bonus
* Re-enabled Supplementaries' Ash: burnt blocks and mobs that die while burning leave Ash
  * Burnt Logs now also drop 1-4 Ash
  * Soap, Soap Block and Bubble Blower are back
* Updated Mods
  * Amendments 2.2.7 -> 2.3.0
    * Players and mobs standing upright in water now move their arms and legs as if treading water
    * Holding jump in water keeps you at the surface with your head out instead of bobbing up and down
    * You can only push yourself up in water when it's at least chest deep or you're next to a ledge
    * Pets following you now also come with you through portals, and Ender Pearls keep you on your mount
    * Items you pick up go straight into a container (Bundle, Shulker Box, ...) held in your offhand
  * Collective 8.87 -> 8.88
  * Enhanced AI 4.3.3.0 -> 4.3.3.1
    * Mobs lunge twice as far, as ground friction was cutting their lunges short, and stand still for less time before lunging
  * InsaneSurvivalOverhaul 5.16.5.0-beta -> 5.16.6.0-beta
    * Added the Explosive Barrel (1 Barrel and 1 TNT): explodes instantly like TNT when powered by redstone, set on fire, hit by a burning projectile or caught in an explosion, dropping all the blocks it destroys
    * Added the Mining Charge (2 from 1 TNT, 1 Slime Ball and 3 Iron Nuggets): placed on the face of a block, after a short fuse it digs a 3x3 tunnel 8 blocks long into it, dropping the blocks. Doesn't break Obsidian and other blast-resistant blocks
    * When sleeping, the "Sleeping through this night" message is now "Skipping x hours", also in singleplayer
  * RuneEnchanting 1.5.4.1-beta -> 1.5.4.2-beta
    * The Runic Table also lists the runes that can go on the item when it has no free sockets, grayed out
    * Fixed Earthbend also applying the Efficiency bonus, making tools almost as fast as the right one on blocks they aren't meant for
    * Fixed the Runic Table's highlight hiding the hovered rune's name
  * Sawmill 1.9.0 -> 1.9.2

# 4.10.1-beta
* Re-enabled Storage Drawers' Drawer Controller and Drawer Controller IO, also in their Framed versions
* Diamond and Netherite Horse Armor and Nautilus Armor no longer give Armor Toughness
* Sculk Shriekers that can summon the Warden are easier to break and no longer immune to explosions
* Carrying a block with Carry On always gives the same slowness, no matter how many items it contains
* Glow Berries can no longer be smelted into Naturalist's Glow Goop in the Furnace, only in the Smoker or on a Campfire
* Horses, Skeleton Horses and Zombie Horses can step up 2 blocks instead of 1
* Updated Mods
  * Enhanced AI 4.3.2.0-beta -> 4.3.3.0
    * Tamed Horses, Donkeys, Mules and Llamas no longer wander far from where you dismounted them
    * Guardians, Elder Guardians and other mobs in water no longer get the cave health and follow range bonuses, and Zombies spawning in water no longer become Miners
  * Every Compat 2.11.59 -> 2.11.60
  * GeckoLib 4.9.3 -> 4.9.4
    * Fixed leashes on GeckoLib mobs being rendered multiple times
    * Improved performance
  * InsaneSurvivalOverhaul 5.16.2.0-beta -> 5.16.5.0-beta
    * The Warden is easier to summon: Sculk Shriekers summon it after 2 warnings instead of 4, warnings build up faster and fade more slowly
    * Falling blocks (Sand, Gravel, Concrete Powder, ...) hurt the entities they fall on, more the farther they fall
    * Horses, Donkeys, Mules, Llamas and undead Horses no longer have random stats: every animal of the same type has the same ones. Llamas carry 9 slots, bred Llamas can get more. Animals already in the world get the new stats
    * Netherite Upgrade Smithing Templates are now also duplicated with 1 Diamond
    * Eyes of Ender no longer break when thrown
    * The Turtle Helmet gives Oxygen Bonus (like Respiration) instead of Water Breathing
    * Armadillos shed their scutes as a stackable block, like Turtles, and can no longer be brushed
    * Added the Potion of Resistance, brewed with an Armadillo Scute in an Awkward Potion, also sold by Clerics
    * Wolf Armor no longer breaks: at 1 durability it stays on the wolf but stops protecting it until repaired
    * Broken tools and armor lose their runes' effects until repaired, curses still apply
    * Honeycombs from sheared Beehives and Bee Nests drop out of the clicked face
    * Spider Eyes and Golden Carrots stack to 128
    * Fixed Rich Farmland not showing growth particles
  * JEI 19.71.0.475 -> 19.76.1.478
  * RuneEnchanting 1.5.3.0-beta -> 1.5.4.1-beta
  * Stone Zone 2.11.22 -> 2.11.23

# 4.10.0-beta
* Removed Gravestone
  * **Warning**: existing graves will disappear along with the items inside them. Recover your items from any grave before updating
* Added Dungeons and Taverns Woodland Mansion Replacement
* Added Heartstone
* Added Map Atlases
* Added Quark Oddities
  * Adds Crates, Magnets, Pipes and the Totem of Holding (replacing Gravestone)
* Added the Torches Reimagined resource pack
* Added Vintage Animations
* Added Weaker Spiderwebs
* Vanilla Backport's Backported OST and Naturalist's Custom Spawn Eggs resource packs are now enabled by default
* Crawling (Personality) is now bound to C by default
* Added EMI info pages for Sculk Sensors and Calibrated Sculk Sensors, listing the frequency of each vibration
* Player now steps 1.1 blocks instead of 0.6
  * With this, Step Up rune now increases step height to 2.1
* Disabled Supplementaries' Soap, Soap Block and Bubble Blower: Soap couldn't be crafted, as Ash is disabled
* Disabled the Soulbound rune
* Strongholds no longer generate in rings around the world spawn: they're scattered like other structures, only under land biomes, and generate closer to the surface, sometimes reaching it
  * In existing worlds, Eyes of Ender only lead to strongholds in newly generated chunks
* Villagers are back, with Insane's Survival Overhaul's villagers overhaul: they're obtained by curing zombie villagers, found in abandoned villages, or rarely found as prisoners in Woodland Mansions and Strongholds
  * Villages, Pillager Outposts and Woodland Mansions generate again. Villages are abandoned and only have zombie villagers, outposts no longer respawn pillagers
  * Patrols, Raids and the Wandering Trader are back
  * Re-enabled the Bane of Noses rune
  * Emeralds are back: emerald ore generates rarely underground, pillagers drop them, they can be fished and advancements give them. Emeralds in loot no longer become Runes
  * The Librarian sells random Runes instead of Enchanted Books
  * The Weaponsmith sells Shields+'s Copper, Iron, Golden and Diamond Shields instead of the vanilla Shield
  * Villagers also sell blocks, wood and food from the pack's mods: Quark's stones (Mason), modded logs (Leatherworker), Naturalist's meats (Butcher), Duck and colored Eggs (Farmer)
  * Sawmill's Carpenter and Supplementaries' Red Merchant now follow the same trading rules as other villagers: everything costs 1 Emerald, plus part of the iron for Bombs, Cannons and Cannonballs, and is sold few times
  * Tropical Stew and Maple Cream Pie can be asked by villagers as Local Flavours
  * Sawmill's Carpenter houses and Incubation's Chicken Coops no longer generate in villages
* Silverfish no longer get Enhanced AI's extra health in caves
* On death, worn armor, the offhand and hotbar items with durability are kept, losing 15% durability. Everything else goes into the Totem of Holding. Items with Curse of Vanishing are still destroyed
* Updated Mods
  * Architectury 13.0.11 -> 13.0.12
  * Bits and Balance 2.5.4 -> 2.5.9
  * Collective 8.86 -> 8.87
  * CreativeCore 2.13.54 -> 2.13.55
  * Ecologics 2.3.10_1 -> 2.3.11
  * Enhanced AI 4.2.7.2 -> 4.3.2.0-beta
    * Smiths repair nearby damaged Iron Golems, and badly damaged golems walk to them to be repaired
    * Wounded villagers eat food from their inventory to heal
    * Mobs now walk to a nearby ladder to reach a target higher up, climb at the player's speed and can attack while climbing. Miners no longer break the ladders they climb
    * Bees no longer wander far from their hive and get lost
    * Angry Creepers have 50% knockback resistance
    * Zombies, Piglins, Vindicators and Skeletons and their variants (when holding a melee weapon) stop for a moment and then lunge at you when 3 to 5 blocks away
    * Phantoms grab the entities they hit and carry them in the air until hit back, also with projectiles. They give Slow Falling on hit and when they let go
    * Skeleton and Zombie Horses are no longer hostile towards players
    * Mobs with Fire Resistance no longer panic when on fire
  * Every Compat 2.11.58 -> 2.11.59
    * Fixed missing textures on Storage Drawers' Drawers made from modded woods
  * FWA 1.3.4 -> 1.3.8
    * Improved performance with many animated blocks
  * JEI 19.70.0.469 -> 19.71.0.475
  * InsaneSurvivalOverhaul 5.15.2.0 -> 5.16.2.0-beta
    * Added the villagers overhaul (see above): villagers can no longer breed and are cured with a Golden Carrot instead of a Golden Apple, cured villagers rest for a day before working (Convalescence), prices never go below the base price, villagers only sell, restock once per day and keep their job once they take one
    * Sponges dry in the sun and get wet in the rain again
    * The Wandering Trader buys 2 items, then sells plants and blocks from other biomes and maps to surface structures
    * Hero of the Village makes villagers gift items they sell, based on the effect level
    * Lingering Potions now stack up to 4
    * Spider Eyes no longer have reduced stack size
    * Piglins barter 1~2 Ender Pearls instead of 2~4
    * Fixed Looting being able to lower mob drops: it now gives +1 drop with a 33.3% chance per level (Ender Pearls 20%)
    * Golden tools and weapons deal less damage, about as much as Copper
    * Added Pouches, crafted with Cloth: up to 3 can be carried without slowdown, each extra one slows you down more
    * Sacks are now Nether Pouches: Shulker Boxes are crafted with 2 Pouches, 6 Crimson or Warped Planks and a Blaze Rod, keeping the Pouches' contents, and use the vanilla textures. The "Not a Shulker Box" advancement moved to the Nether tab
  * Kotlin for Forge 5.12.0 -> 5.13.0
  * Loot Integrations 4.7 -> 4.9
  * Particle Rain 4.0.3 -> 4.0.4
    * Rain and heavy rain now fade in and out with the weather's intensity
    * Fixed heavy rain sometimes appearing while the weather turns clear or starts raining
    * Fixed particle density dropping a lot while moving
  * RuneEnchanting 1.4.5.0 -> 1.5.3.0-beta
    * Added the Runic Table (2 Diamonds and 4 Obsidian): stores an unlimited amount of runes, shared by every player, and applies or removes them from items without ever overloading them
    * Added new runes: Sprinty (leggings), Life Steal, True Damage, Executioner and Weak Spot (weapons, bows and crossbows), Sniper and Shatterburst (bows and crossbows), Puller (fishing rods) and Exchange (tools)
    * Curse of Inefficiency and Curse of Slow Strike have been merged into Curse of Slow Swing (-50% mining speed, -20% attack speed), which can be applied to both weapons and tools. Existing runes are converted
    * Curse of Short Arm and Curse of Explosion can now be applied to mining tools and shears. Curse of Explosion also triggers when breaking blocks
    * Explosive and Curse of Explosion now show fuse particles and a sound on marked entities, and both have 0.6 explosion power
    * Thrown Tridents now count as ranged attacks for rune effects, and charge Electrocution
    * Vibration Detection now has only a chance to apply Glowing, and now works on players
    * Added the Momentum rune (tools, weapons, Tridents, leggings, Horse and Wolf Armor): breaking blocks, walking and fully charged attacks stack up mining, movement and attack speed
    * Horse Armor and Wolf Armor can now have runes
    * Protection no longer reduces Poison and Wither damage
  * Snow Under Trees 1.5.1 -> 1.7
    * Snow now generates under trees with full-block branches
  * Stamina 2.1.0.0 -> 2.1.0.1
    * Fixed the stamina overlay sometimes covering half a heart more than the current health
  * Supplementaries 4.0.2 -> 4.1.4
    * Added the Redstone Lantern, crafted with a Redstone Torch surrounded by Iron Nuggets
    * Cannons now have a shooting animation, and players shot out of a Cannon damage the entities they fly through. Pigñatas can be fired from Cannons

# 4.9.2
* Removed No Chat Reports, as it was taken down from CurseForge due to [pressure from Mojank/Microslop](https://www.youtube.com/watch?v=Ap1dBjz74tc)
* Removed Incubation's Nests: they only worked with Chickens, not with Naturalist's Ducks and Turkeys. They're no longer craftable or generated in the world
* Disabled Quark's Ender Watcher: Supplementaries' Voidman Head already emits a redstone signal when looked at
* Phantoms no longer pick up and carry players (disabled Bits and Balance's Phantom Pickup)
* Removed Progressive Bosses' Elder Guardian Spike and Nether Star Shard, along with their Trident and Nether Star recipes: Tridents are already crafted with Trident Fragments, and the shards couldn't be obtained
* Elder Guardians drop their vanilla loot again, including Trident Fragments and the Tide Armor Trim Smithing Template, which Progressive Bosses had replaced. They now drop 2/4/6 Wet Sponges depending on their level
* Added EMI info pages for Supplementaries' blocks and items, and for the vanilla blocks and items changed by Amendments, explaining what they do. Also added pages for Bits and Balance's Glow Goo, Boatload's boats, Clayworks' Kiln and Pottery Table, Ecologics' blocks and items, Graves, Hang Gliders, Labels, Naturalist's blocks and items, the Saw, Shields, Storage Drawers, Straw Statues and Vanilla Backport's blocks and items
* Removed items (e.g. the Reinforced Hang Glider) no longer show up in EMI recipes, they were only hidden from the item list
* Fixed fog not getting denser in the rain and starting farther than intended: Cirrus overrode Insane's Survival Overhaul's fog distance (disabled Cirrus' "Fog uses horizon color")
* Known issue: unwaxed Lightning Rods don't attract lightning (Vanilla Backport bug). Wax them with a Honeycomb, waxed and oxidized ones work
* Updated Mods
  * Bits and Balance 2.5.2 -> 2.5.4
  * Collective 8.85 -> 8.86
  * CreativeCore 2.13.53 -> 2.13.54
  * Every Compat 2.11.57 -> 2.11.58
  * Experience Tweaks 1.1.6.0 -> 1.1.6.1
    * Anvil repairs in EMI now respect the max repair (e.g. a Netherite Shovel repaired with a Diamond now shows half a repair instead of a full one)
    * Anvil repairs in EMI now have a tooltip showing how much durability each material repairs, the max repair and how many materials are needed
  * InsaneLib 2.5.3.0 -> 2.5.3.1
    * Fixed many recipes missing when first loading a world, until `/reload`
  * InsaneSurvivalOverhaul 5.15.1.0 -> 5.15.2.0
    * Redstone Torches now use the vanilla recipe (1 Redstone + 1 Stick -> 1), instead of requiring grass and giving 2
    * Added EMI info pages for Insane's Survival Overhaul's blocks and items and for the vanilla ones it changes (e.g. Daggers, Shortbow, Beacon, Rich Farmland, Beds, Sponges, Campfires, Spawners, Totem of Undying)
    * Repair Kit repairs are now shown in EMI as crafting recipes, with the Repair Kits needed to fully repair each item
    * Auto breeding animals now pick the closest animal they can mate with: Horses and Donkeys can auto breed with each other (making Mules), and Horses, Donkeys and Llamas must be tamed and at full health
    * Auto breeding now slows down and stops based on the animals of any type nearby, not only of the same type
    * Horse Armors now give back 3 materials when recycled instead of 5, like other items without durability (75% of the material)
    * EMI now shows the actual recycling output of items without durability (e.g. Hoppers, Minecarts, Rails), it showed less than what you actually got
  * OctoLib 0.6.3 -> 0.6.3.2
  * Stone Zone 2.11.21 -> 2.11.22

# 4.9.1
* Removed EMI Loot
* Wither Skeletons no longer spawn with Wither Coated on their sword
* The saturation required for food to heal over time instead of instantly now accounts for the 40% saturation increase (4 -> 5.6), so foods heal as they did before it
* Prickly Pears now grow slower outside Deserts and without sunlight, like Cactus
* Reduced Prickly Pear nutrition (2.8 -> 2.1 health) and Cooked Prickly Pear nutrition (6 -> 5 health over time)
* Copper Horse Armor can now be recycled in the Blast Furnace into 5 Copper Ingots, like other Horse Armors
* Naturalist animals' meat drop chance reduced: 50% -> 40% (+20% per Looting level), like other animals
* Updated Mods
  * Bits and Balance 2.5.1 -> 2.5.2
  * Collective 8.84 -> 8.85
  * InsaneSurvivalOverhaul 5.15.0.0 -> 5.15.1.0
    * Netherite rebalanced to be closer to Diamond but much more durable
      * Netherite tools and weapons durability increased: 2437 -> 3650 (Axe 1950 -> 2920)
      * Netherite attack speed penalty reduced: 12.5% -> 5%, Netherite now deals slightly more DPS than Diamond
      * Netherite Armor durability increased: 429 / 624 / 585 / 507 -> 635 / 924 / 866 / 751
      * Netherite Armor points reduced: 4 / 7 / 6 / 3 -> 3.5 / 6 / 5.5 / 3 (20 -> 18 total)
      * Netherite Armor sprint slowdown reduced: 70% -> 60%
    * Quartz Arrows reworked: they now deal more damage (0.5 -> 2.5), but 40% of it is converted into Piercing Damage, instead of a bonus Piercing hit
      * Power and the bow's damage multiplier now affect the Piercing part too
      * Recipe is now more expensive: 1 Arrow + 1 Quartz -> 1 Quartz Arrow (was 2 Arrows + 1 Quartz -> 2)
    * Runed items can no longer be recycled in the Blast Furnace
    * Rotten Flesh drops are now converted to Cloth 25% of the time (was 35%), but Torches crafted with Cloth now give 4 instead of 3
    * Meat drop chance from Cows, Sheep, Mooshrooms, Pigs, Hoglins, Chickens and Rabbits reduced: 50% -> 40% (+20% per Looting level)
    * Elder animals now get the same bonuses as adults: they drop double loot and Elder Sheep drop double wool when sheared
    * Leashed mobs are now pulled towards the holder from 10 blocks instead of 6
    * Wardens, Elder Guardians and bosses that kill a player no longer get the Player Killer bounty
    * The Main Bed info message is no longer displayed if you already have a main bed set
    * Fixed babies being considered elders
  * RuneEnchanting 1.4.4.0 -> 1.4.5.0
    * Atmospheric has been split into two Runes, existing Atmospheric Runes become Sunlit
      * Sunlit: gain mining and brushing speed under the sun. Can be applied to mining tools, shears and brushes
      * Moonlit: gain attack speed under the moon light. Can be applied to weapons
      * Removed the reduced durability consumption in the rain
    * Increased Thorns damage chance (25% -> 35%)
    * Charged Jump now reaches Jump Boost X in 2.5 seconds (was Jump Boost VIII in 3.2 seconds)
    * Dwarfing now gives the max bonus mining speed in the Nether
    * Fixed bows and crossbows with Multishot starting to draw/load with fewer arrows than required, then not shooting/loading anything. They now can't be used at all without enough arrows

# 4.9.0
* Added Progressive Bosses
* Added EMI Loot
* Added JEI
  * This makes Kiln recipes show up in EMI
* Removed Beautiful Potions
* Removed Bits and Balance's Kiln recipe and its EMI category, as Clayworks already adds a Kiln
* Leaders now have a 25% chance to drop their Banner when killed by a player (previously guaranteed)
* Sculk Shriekers are now extremely hard to break and immune to explosions
* Increased Maple Cream Pie saturation (5.04 -> 20.16, now eaten in 4.08 seconds)
* Advancements with multiple criteria now list the ones still missing instead of the ones already obtained
* Fixed Haste and Mining Fatigue descriptions mentioning attack speed, which they don't affect
* Updated Mods
  * Bits and Balance 2.5.0 -> 2.5.1
    * Wood can no longer be cut in the Stonecutter, use the Sawmill instead
  * Collective 8.82 -> 8.84
  * Enhanced AI 4.2.7.1 -> 4.2.7.2
  * InsaneLib 2.5.2.0 -> 2.5.3.0
  * InsaneSurvivalOverhaul 5.14.4.0 -> 5.15.0.0
    * Reworked the Beacon: the vanilla recipe now gives a new Beacon, with a single selectable effect and a level for it
      * 15 effects available: Speed, Jump Boost, Block Reach, Haste, Fire Resistance, Vigour, Invisibility, Strength, Resistance, Night Vision, Slow Falling, Regeneration, Regenerating Absorption, Entity Reach and Ghostly
      * Each effect level requires a certain number of pyramid layers, up to 4 (e.g. Strength I and II require 3 layers, Strength III requires 4)
      * Range is 16 blocks + a bonus based on the blocks of the pyramid, reduced by higher effect levels, up to 181 blocks with a full Netherite pyramid
      * Also affects tamed animals
      * If the pyramid gets smaller, the effect level is lowered, or the effect is suspended if the pyramid is too short. The selection is kept and works again once the pyramid is rebuilt
      * No longer requires payments
    * Golden Carrots can no longer be fed to Horses, Donkeys and Mules and no longer attract them, which are now attracted by Apples and Carrots
    * Auto breeding chance now decreases gradually when there are more than 10 animals of the same type within 16 blocks, stopping at 16 (previously full chance until stopping at 18)
    * Fixed Air Affinity making mining off ground faster than on ground
    * Fixed Glow Blocks and their alignment HUD disappearing from some angles when behind walls
    * Fixed Regenerating Absorption effect having no name and icon
  * Moonlight 3.8.2 -> 3.8.3
  * RuneEnchanting 1.4.3.0 -> 1.4.4.0
    * Brushes now have 2 sockets and can get durability Runes, Reach and Telekinesis (sends the uncovered item directly to your inventory)
    * Efficiency (+100%), Atmospheric (up to +150% under the sun) and Curse of Inefficiency (-50%) now affect brushing speed
    * Sculk Catalysts (50%) and Sculk (0.1%) now have a chance to drop a random Rune, Curses included, when broken without Silk Touch
    * Runes in item tooltips are now sorted by name, with Curses first
  * Shields+ 2.3.0.2 -> 2.3.1.0
    * Removed the Ablaze Rune, the Flame Rune now applies to Shields and does the same. Existing Ablaze Runes are converted to Flame

# 4.8.2
* Mobs (zombies and leaders) now spawn with ISO's Copper equipment instead of the Vanilla Backport's one, that couldn't be smelted
* Mobs from Spawners and Trial Spawners can no longer be Leaders, and mobs from Trial Spawners can no longer be Miners
* Angry Creepers no longer explode on death
* Drowned now have a 7.5% chance (+1.25% per Looting level) to drop a Trident Fragment
* Tridents are now repaired with Turtle Scutes (up to 25%) instead of Prismarine Shards and Crystals, which are no longer obtainable
* Tridents can also be repaired with Trident Fragments, each one repairs 50%
* Naturalist animals' meat drops now follow the new livestock rules: 50% chance (+20% per Looting level) to drop 1 meat, or 1-3 for Boars, Elephants, Rhinos and Mammoths (previously guaranteed or 0-2, without Looting)
* Maple Cream Pie is now the same as Pumpkin Pie (saturation 12.6 -> 5.04, eaten in 1.92 seconds) and no longer gives Haste
* Lowered Tropical Stew nutrition
* Fixed conflicting Cake recipes, one of which crafted a Maple Cream Pie
* Fixed Maple Cream Pie being named Cake
* Updated Mods
  * Collective 8.80 -> 8.82
  * CreativeCore 2.13.52 -> 2.13.53
  * Ecologics 2.3.10 -> 2.3.10 (hotfix)
  * Enhanced AI 4.2.7.0 -> 4.2.7.1
    * Fixed attacked animals not making nearby animals panic
  * Every Compat 2.11.56 -> 2.11.57
    * Improved the textures of Storage Drawers' Drawers for modded woods
  * Incendium: Biomes Only 3.1.0 -> 3.2.0
  * InsaneLib 2.5.1.0 -> 2.5.2.0
  * InsaneSurvivalOverhaul 5.14.3.0 -> 5.14.4.0
    * Camels, Sniffers and Armadillos can no longer be bred manually, like other animals
    * When an animal falls in love on its own, the closest animal of the same type within 8 blocks also falls in love. Auto breeding chance lowered to compensate: 2 animals take ~1 hour on average, 10 animals ~12.5 minutes
    * Fixed Looting lowering the meat, fish and Rabbit Foot drop chance instead of increasing it
    * Cows, Mooshrooms, Sheep, Chickens and Rabbits now have a 50% chance (+20% per Looting level) to drop meat (previously 30%, Rabbits 60%)
    * Pigs and Hoglins now have a 50% chance (+20% per Looting level) to drop 1-3 Porkchops
    * Chickens drop 1-2 Feathers instead of 1-3
    * Mooshrooms can be stewed or milked every 60 minutes instead of 20
    * Well Fed animals no longer produce as fast: Chickens lay eggs every ~11 minutes instead of ~7.5, milking cooldown is reduced by 25%
    * Young animals now produce like Elders (+20% egg laying time, +50% milking cooldown)
    * Pumpkin Pie, Apple Pie, Spider Eye and Honey Bottle now give less saturation, and Pies are eaten faster
    * Fixed Honey Bottles not having lowered nutrition
    * Fixed Shortbows not usable as furnace fuel
    * Fixed EMI showing Recycling recipes' output without the output multiplier
    * Fixed Hoglins, Goats, Axolotls and Frogs still being breedable manually
    * Fixed dropped Netherite equipment not being immune to fire, lava and explosions
  * Moonlight 3.8.1 -> 3.8.2
  * OctoLib 0.6.2 -> 0.6.3

# 4.8.1
* Removed Archeological
* Removed Quark's Golden Apple Crate, as Golden Apples are removed
* Re-enabled Quark's Rotating Bundles
* Bundles can no longer be dyed, as colored Bundles aren't compatible with Quark's Rotating Bundles
* Halved the Arrow bonus damage of Runes
  * Sharpness 100% -> 50%
  * Bane of Hissing, Impaling, Water Coolant, Smite and Bane of Noses 200% -> 100%
  * Rage and Fire Surge (max) 300% -> 150%
* Efficiency Rune now gives +100% Mining Speed, instead of +80% and +2.5
* Enduring Rune no longer gives +80 flat Durability, only the +200%
* Reduced the Damage Reduction of Blast, Fire, Projectile, Melee and Magic Protection Runes from 40% to 30%
* Parched now have Enhanced AI's skeleton behaviours and the same drops as other Skeletons
* Nautiluses can no longer be bred manually, like other animals
* Pale Oak and Poplar now follow the same rules as other woods: Buttons and Pressure Plates need Redstone, leaves no longer drop Saplings, which are crafted from leaves with Shears
* Hoes now also harvest Bushes, Firefly Bushes and Dry Grass
* Dispenser Minecarts now stack to 16 like other Minecarts
* Copper and Netherite Horse Armor and Nautilus Armor now stack to 16 like other Horse Armor
* Maple Cookies now give Energy Boost
* Tropical Stew now uses the drinking animation
* Speaker Blocks now require an Amethyst Shard instead of an Emerald
* Tridents crafted with Trident Fragments now require Turtle Scutes instead of Prismarine Shards, which are no longer obtainable
* Redstone Randomizers now require a Nautilus Shell instead of a Prismarine Crystal, which is no longer obtainable
* Removed Supplementaries' Bed recipe from Feather Blocks, as it skipped Cloth and Wool
* Bones can no longer be smelted into Bone Meal, as it gave more than crafting
* Shortbows can now be found in Vaults alongside Bows and Crossbows
* Normal Vaults can now also contain Diamond, Ice, Quartz and Explosive Arrows or a Quiver
* Philip's Ruins' chests with fixed Enchanted Books, enchanted gear, Emeralds or Golden Apples now use loot tables, so they give Runes instead
* Nerfed the loot of Philip's Ruins' surface structures: Ancient Ruins, Ancient Towers and Level Three Ruins now use the low-tier loot instead of diamonds and diamond gear
* Philip's Ruins' Ocean Ruins and Ocean Fortress chests no longer contain diamond gear (Diamonds are still there)
* Fixed 6 empty chests in Philip's Ruins' Field Stone Ruins and Level Two Ruins
* Updated Mods
  * Collective 8.75 -> 8.80
  * Ecologics 2.3.9 -> 2.3.10
    * Dispensers now work with Spiles and Maple Sap Cauldrons
    * Spiles and Maple Sap Cauldrons now output a comparator signal
    * Fixed Hanging Coconut dupe
  * Enhanced AI 4.2.6.0 -> 4.2.7.0
  * InsaneSurvivalOverhaul 5.14.2.0 -> 5.14.3.0
    * Increased Diamond Armor durability (Helmet / Chestplate / Leggings / Boots): 209 / 304 / 285 / 247 -> 363 / 528 / 495 / 429
    * Increased Netherite Armor durability: 204 / 296 / 278 / 241 -> 429 / 624 / 585 / 507
    * Decreased Golden Armor durability: 72 / 104 / 98 / 85 -> 44 / 64 / 60 / 52
    * Increased Golden tools and weapons durability from 64 to 102 (Axe from 51 to 82)
    * Shortbows can now have the same Runes as Bows
    * Minecarts with entities and Chest Minecarts now force load chunks only while moving, fixing RAM usage growing while exploring (e.g. because of Mineshafts' Chest Minecarts)
    * Fixed Bows feature overriding the bonus damage of Runes on Arrows
    * Fixed Ominous Trial Vaults never dropping the Divine Fragment (now 80% chance)
  * Item Block Info HUD 1.1.1.1 -> 1.1.1.2
  * Moonlight 3.7.2 -> 3.8.1
  * Particle Rain 4.0.2 -> 4.0.3
    * Fixed rain being less dense than it should
    * Fixed wind sound and sandstorms appearing outside the Overworld
    * Reversed wind direction to match the clouds
  * RuneEnchanting 1.4.0.1 -> 1.4.3.0
    * Runes can now be placed in Chiseled Bookshelves
    * Enchanted Books in Chiseled Bookshelves generated in structures are now replaced with random Runes
    * Protection and Feather Falling Rune tooltips now state that their Damage Reduction is capped at 80% combined
    * Fixed weapon Runes working when hitting in melee with Bows and Crossbows
    * Fixed Bastions favoring Swift Sneak and Ancient Cities favoring Soul Speed
    * Fixed Melee Protection also reducing damage not caused by melee attacks, such as fall, lava, falling blocks and Creeper explosions
    * Fixed Ominous Trial Vaults not favoring their specific Runes
  * Sawmill 1.8.1 -> 1.9.0
  * Shields+ 2.3.0.1 -> 2.3.0.2
    * Wooden Shields can now be used as furnace fuel

# 4.8.0
* Added Hellish Trials
* Added Moog's Nether Structures
* Removed Eternal Nether
* Brushes now have 1 Rune socket and can have the Luck Rune, which increases brushing rewards (except Emeralds)
* Increased the search radius of Explorer Maps from 75 to 600 chunks
* Naturalist mobs no longer get Enhanced AI's movement and swim speed bonus
* Re-enabled the Crafter and the Observer
* Disabled Vanilla Backport's Locator Bar
* Disabled Vanilla Backport's new Bundle interface
* Philip's Ruins' Ancient Crypt now has low-tier loot instead of diamond gear
* Added missing effect descriptions (Returning, Displacement, Resurfacing, Bioluminescence, Antivenom, Breath of the Nautilus, Resilience)
* Updated Mods
  * Bits and Balance 2.4.3 -> 2.5.0
    * Reworked brushing loot, which now gives more Runes
  * Collective 8.73 -> 8.75
  * Ecologics 2.3.8 -> 2.3.9
    * Added Maple trees, with Sap, Syrup and a full wood set
  * InsaneSurvivalOverhaul 5.14.0.0-beta -> 5.14.2.0
    * Saplings now require Shears in the recipe
    * Spectral Arrows in the Fletching Table now take 2 Arrows and 1 Glowstone Dust and make 2 Spectral Arrows
    * Added Potion of Recall

# 4.7.0
* Added Ecologics
* Added Naturalist
* Added Every Compat and Stone Zone
* Added a Desert Ruins Map, found in Abandoned Camp chests (15% chance)
* Spectral Arrows and Rope Arrows are now crafted in the Fletching Table; Rope Arrows can still be refilled in the crafting grid
* You are no longer slowed down in snow
* Doubled the chance of Enhanced AI mobs blocking with a shield
* Enabled Vanilla Backport's modern bundle interface (scroll to select the item to take out); disabled Quark's Rotating Bundles as it conflicts with it
* Bundles can be dyed again
* Disabled Quark's Crabs
* Fried Eggs can no longer be cooked in furnaces
* Fixed recycling tools giving full output
* Fixed Dungeons and Taverns books in Desert and Jungle Ruins loot being plain or empty instead of giving a rune
* Updated Mods
  * Amendments 2.2.5 -> 2.2.7
  * Balm 21.0.66 -> 21.0.67
  * Cirrus 1.4.1 -> 1.4.2
  * Collective 8.69 -> 8.73
  * CreativeCore 2.13.51 -> 2.13.52
  * Fancy World Animations 1.2.31 -> 1.3.4
  * InsaneLib 2.5.0.4-alpha -> 2.5.1.0
    * Fixed right-clicking items into Sacks in the inventory causing them to split by 99
    * Endermen can no longer teleport inside full blocks that can be passed through (e.g. cobwebs, powder snow), where they could get stuck
    * Fixed an error spamming the server log when a server list ping fails

# 4.6.0
* Removed Inventory Totem
* Removed Underlay
* Enhanced AI Leaders now wear a full trimmed copper, chainmail, golden, iron or (rarely) diamond armor and a banner on their head; reinforcements chance now reaches 100% at 3 damage instead of 1
* Repair kits can now repair items up to 100% instead of 80%
* Hang Glider durability consumption doubled (1 every 5 ticks instead of 10) and durability halved (818 -> 409)
* Disabled Quark's Compasses Work Everywhere, compasses spin randomly in the Nether and End again
* Explosive rune delay reduced from 5 to 3 seconds
* Supplementaries' Blast Armor Trim can now be duplicated with 1 diamond, like the vanilla ones
* Removed duplicate Name Tag recipes, only the vanilla-like one (paper + any nugget) is kept
* Fixed mobs spawning with Vanilla Backport copper tools instead of Insane's Survival Overhaul ones
* Updated mods
  * Amendments 2.1.11 -> 2.2.5
    * Walls, fences and panes now all connect to each other
    * Added a smooth hotbar slot animation
    * Axolotl buckets show the color of the axolotl inside
    * Following pets teleport with you instantly when you teleport
  * Ambient Sounds 6.3.10 -> 6.3.11
  * Collective 8.58 -> 8.69
  * Enhanced AI 4.2.4.0 -> 4.2.6.0
    * Shielding now works like vanilla shields: only damage coming from the front can be blocked, but projectiles and explosions can be blocked too
    * Fixed skeletons randomly strolling away while shooting
    * Fixed polar bears attacking without cubs nearby, witches no longer healing raiders and foxes attacking anything that hurt something
    * Fixed leaders spawning far less reinforcements than intended
    * Fixed Actual Blindness reducing mobs follow range way more than intended
    * Fixed miner mobs being unable to mine blocks that don't need a specific tool (e.g. glass, wool)
  * Experience Tweaks 1.1.5.1 -> 1.1.6.0
  * InsaneLib 2.4.33.2 -> 2.5.0.4-alpha
    * Mods now have a config screen in the Mods list
    * Fixed falling blocks getting stuck forever on top of slime blocks
  * InsaneSurvivalOverhaul 5.13.0.0 -> 5.14.0.0-beta
    * Blocks in the Nether are now 1.5x harder to break
    * Iron, golden and copper items without durability (bars, chains, lanterns, buckets, doors, hoppers, minecarts, rails, anvils, ...) can now be recycled in the Blast Furnace, giving back 75% of the materials
    * Horse Armors can now be recycled into 5 ingots (or diamonds) instead of 1 nugget
    * Iron, golden and chainmail equipment can no longer be smelted into 1 nugget, recycle them in the Blast Furnace instead
    * Golden Armor total armor increased from 5 to 9, Chainmail Armor decreased from 15.5 to 13
    * The delay between breaking blocks is now based on the actual mining speed against the broken block (Efficiency, Haste, etc. included)
    * Thrown tridents damage is now based on the trident attack damage
    * Fixed health regen reduction while in combat not working properly
    * Fixed Stuck Arrows dropping arrows 100 times less than intended, any arrow type now counts
    * Fixed items picked up by mobs (e.g. lost by players) no longer being guaranteed to drop after their chunk was reloaded
    * Fixed Better Hardcore Death deleting the block at the player's feet
    * Fixed tired players being able to sleep with monsters nearby and Tired levels being gained too early
    * Fixed chunks force loaded by minecarts staying loaded forever after a server restart
    * Fixed repair kits consuming other items in the crafting grid
    * Lots of other fixes
  * Mobs Properties Randomness 6.1.10.0 -> 6.2.1.0
  * ModernFix 5.27.26 -> 5.27.27
  * No Hunger 2.1.0.1 -> 2.1.1.0
    * Eating a food that heals over time no longer replaces a higher health left to regenerate
    * Fixed the food tooltip showing half of the real overtime regeneration duration, now also takes into account Well Fed and Curse of Malnutrition
    * Fixed the overtime regen overlay not showing after logging in, respawning or changing dimension
  * Platform 1.4 -> 1.4.2
  * Puzzles Lib 21.1.64 -> 21.1.66
  * Quark 4.1-487 -> 4.1-488
    * Forgotten Hat no longer gives 1 armor
    * Foxhounds now also sleep on smokers and blast furnaces
    * Pumpkins and skulls can now be equipped with Expanded Item Interactions
  * RuneEnchanting 1.3.2.3 -> 1.4.0.0
    * Bows and crossbows now share all their runes (e.g. Multishot on bows, Infinity on crossbows); Quick Charge and Curse of Slow Charge now also affect bows
    * Melee weapon runes (Sharpness, Smite, Fire Surge, Explosive, ...) can now be applied to bows and crossbows and work on the arrows shot
    * Power has been removed and merged into Sharpness
    * Reworked Electrocution: dealing damage charges the weapon, after 20 damage the hit discharges on the target and the 4 nearest entities
    * Decreased Leather armor sockets
    * Curse of Blood Pact and Blood-fueled damage now bypasses armor
    * Items with more runes than sockets have their runes inactive until removed with a grindstone
    * Fixed the bonus damage from runes such as Hunter being ignored
    * Fixed runes on weapons and tools working while held in the offhand
    * Lots of other fixes
  * Stamina 2.0.0.4 -> 2.1.0.0
    * Stamina consumed by jumping is now affected by the out of combat multiplier, like sprinting
    * Fixed attacking other players not counting as being in combat
    * Fixed stamina not being locked when health dropped below the threshold while sprinting
  * Tiny Takeover Backport 1.6.3 -> 1.8.2
  * Vanilla Backport 1.1.7.10 -> 1.2.2
    * Added features from the Copper Age drop (Copper Golems, Copper Chests, copper lanterns, chains and bars, ...)
      * Copper Chains cost 3 copper nuggets, like Iron Chains
      * Copper Chests, Bars, Chains and Lanterns can be recycled in the Blast Furnace
    * Added features from the Mounts of Mayhem drop (Nautiluses, Zombie Horses, Camel Husks, Parched skeletons, ...)
    * Added the Dappled Forest from the Wilderness Bound drop
    * Thrown Ender Pearls now load chunks while traveling
  * Vibrant Parrots 21.1.0 -> 21.1.1

# 4.5.9
* Enhanced AI: TNT-like creepers chance reduced from 25% to 5%
* Updated mods
  * Collective 8.56 -> 8.58
  * InsaneSurvivalOverhaul 5.12.6.0 -> 5.13.0.0
    * Firework Rockets recipes now output 5 instead of 3 and Firework Stars 2 instead of 1
    * Firework Stars can now be added to already crafted Firework Rockets
    * Lava now smelts 256 items instead of 100
    * Chickens can no longer auto breed
    * Fixed Shulker Boxes losing auto pick-up when placed and broken
    * Fixed zombies replacing zombie villagers keeping vanilla enchantments instead of having them converted to runes
  * Platform 1.3.3 -> 1.4
  * Stamina 2.0.0.3 -> 2.0.0.4
    * Fixed stamina overlay shaking differently from hearts at low health

# 4.5.8
* Fixed Deep Ruins and Underground Ruins maps never dropping from archaeology
* Updated mods
  * Bits and Balance 2.4.1 -> 2.4.3
  * Collective 8.53 -> 8.56
  * Experience Tweaks 1.1.4.0 -> 1.1.5.1
    * Mace (Breeze Rods), Elytra (Phantom Membranes) and Wolf Armor (Armadillo Scutes) can now be repaired in the anvil
    * Fixed Turtle Shell anvil repair not working
    * Fixed crafting grid repair recipes consuming more materials than needed
    * Many other anvil fixes
  * InsaneLib 2.4.33.1 -> 2.4.33.2
  * Item Block Info HUD 1.1.1.0 -> 1.1.1.1
  * No Hunger 2.1.0.0 -> 2.1.0.1
    * Fixed overtime regen overlay shaking differently from hearts at low health
  * Stamina 2.0.0.2 -> 2.0.0.3
  * Supplementaries 4.0.1 -> 4.0.2
    * Fixed a dupe with the pulley

# 4.5.7
* Re-enabled Hoppers and Hopper Minecarts
* Item Block Info HUD: removed coordinates when holding compass
* In servers, time will now stop when no players are online
* Enduring rune bonus durability increased from +100% to +200% (3x)
* Updated mods
  * Collective 8.51 -> 8.53
  * InsaneSurvivalOverhaul 5.12.5.0-beta -> 5.12.6.0
    * Mobs named with a Name Tag now show a death message in chat when they die
    * Fixed Chainmail armor not recyclable like other metal armors
  * Lithostitched 1.8.0 -> 1.8.1
  * MidnightLib 1.9.3 -> 1.10.0
  * Stamina 2.0.0.1 -> 2.0.0.2

# 4.5.6
First public release
