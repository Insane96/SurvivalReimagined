# Streams Reflowing -- hydraulic banks (your overrides)

Hydraulic banks are the bank model of every new world. The banks are not painted in rings out from the
water (a style may add rings by height, below, and the water's work goes over them): every stream lays loose cover
(sediment) on its banks and bed and the water washes it away where it works hard -- fast and steep
reaches, the outer side of bends, below waterfalls, at junctions -- and drops it where it slows down --
the inner side of bends, flat reaches, the mouth into a lake or the sea. Where the cover is washed off,
the ground underneath (subsurface) shows. Big rivers work a broad strip; a brook bares a block, two on a bend.

A world keeps the bank model it was created with. The classic bank styles (`../bank_styles/`) are used
only by worlds made with classic banks, in a version that still offered them or before hydraulic banks
existed. Those worlds keep their classic banks.

The built-in styles come in groups, one style per group of biomes, each with its own mix of blocks:
lush lowland (plains, meadows, broadleaf woods), wet lowland (swamps), jungle, conifer (taiga), snowy,
rocky (mountains, windswept hills, stony shores), dry grassland (savanna), desert, badlands, coast
(beaches: a warm style and a cold one), and warm, temperate and cold water; mangrove swamps and mushroom fields have their own, and a
catch-all covers everything else. A group is a biome tag, `#streamsreflowing:bank_groups/<group>`: a
datapack can add its biomes to a group by adding them to that tag. Sand lies only where the land has it
(deserts, beaches, warm seas); clay settles in the still water of lowland, jungle, swamp, coastal and
river banks. They lay no dirt on a bank; dirt ships only in styles for particular modded biomes (Still
Life). Your own styles may use any block.

The built-in styles are not in this folder: they ship inside the mod as a datapack
(`data/<namespace>/streamsreflowing/hydraulic_bank/`), and other mods or datapacks can add to them or
replace them. A file you put HERE wins over every built-in and datapack style. Only the top-level
`*.json` files are read; `examples/` is for reference and is not loaded. Changes apply after a restart and
only to newly generated land.

## A style

```json
{
  "biomes": ["minecraft:plains"],
  "tags": ["#c:is_plains", ["#c:is_forest", "#c:is_cold"]],
  "sediment": [ {"block": "minecraft:gravel", "weight": 4}, {"block": "minecraft:sand", "weight": 1},
                {"block": "minecraft:clay", "weight": 1} ],
  "subsurface": "streamsreflowing:surface",
  "sediment_cover": 0.5,
  "mobility": 0.5
}
```

| field | what it means | default |
|---|---|---|
| `biomes` | biomes this style is for, by name | none |
| `tags` | biome tags this style is for: ANY of them; a [bracketed group] needs ALL of its tags; `#` optional | none |
| `exclude_biomes`, `exclude_tags` | biomes this style never applies to | none |
| `star` | wins over other styles at the same level | false |
| `enabled` | false = leave these banks as the land made them | true |
| `sediment` | the loose material the water sorts: one block, a list, or a weighted mix | `streamsreflowing:surface` |
| `subsurface` | what shows where the cover is washed away: same forms | `streamsreflowing:chameleon` |
| `sediment_cover` | 0..1, how much fresh sediment lies here (0 none, 0.5 the usual look, 1 sediment-rich) | 0.45 |
| `mobility` | 0..1, how hard the water works it (0 calm and mixed, 0.5 the usual look, 1 stripped and sorted) | 0.55 |
| `deposit_fade` | 0..1, stray grains past a sand or gravel deposit (0 = a clean edge) | 0.1 |
| `follows_climate` | true = rain and cold nudge the banks a little (see The climate) | true |
| `surface` | the bank's top where no ring is and the water laid nothing: same forms | `streamsreflowing:surface` |
| `hydraulic` | false = the water lays no cover and washes nothing; the rings and the ground make the banks | true |
| `bed`, `waterline`, `bank`, `top_bank`, `rings` | rings of blocks by height (see Rings by height) | none |
| `ring_reach` | blocks from the water's edge the rings paint to (0 = no limit) | 0 |
| `wander_across` | blocks the lines between the rings move up and down along the bank (0 = level lines) | 1 |
| `wander_along` | blocks of ground one drift of those lines takes | 6 |

No `biomes` and no `tags` = a catch-all for every biome no other style covers.

Two special block ids: `streamsreflowing:surface` = the ground's own top block (the grass, sand or snow the
terrain put there), and `streamsreflowing:chameleon` = the ground's own block under that top (dirt in
plains, sandstone in desert, terracotta in badlands; sand found there reads as sandstone).

A mix: `"sediment": ["minecraft:sand", "minecraft:gravel"]` (equal shares) or
`[{"block": "minecraft:sand", "weight": 3}, {"block": "minecraft:gravel", "weight": 1}]`.

## Rings by height

A style can also paint rings: bands of blocks by HEIGHT against the water surface. They are the base
layer; the water's cover lies over them, and where the water washes the ground bare a ring shows instead
of the subsurface. From the bottom up:

| ring | covers | its height |
|---|---|---|
| `bed` | the heights under the waterline | `depth` blocks (default: all the way down) |
| `waterline` | `below` blocks under the surface to `above` blocks over it | `below` 1, `above` 0 |
| `bank`, `top_bank`, each of `rings` | stacked up the bank | `height` 1 each; the last one runs to the top |

A ring left out is not there. A ring is a block, a list, or `{"block": ..., "pattern": "blobs", ...}` like
a classic ring, plus its height. A ring's detailed rules go under the water's work too: rules on
speed, bend, to_mouth, to_junction, flat_run, steepness and side pick the ring's block with the water on
or off (`{"when": {"bend": "> 0.2", "side": "inner"}, "block": "minecraft:sand"}`), and the water's
cover then lies over the result. Rules on slope, width and point_bar are left out. Ring blocks must be full blocks;
`streamsreflowing:chameleon` is the ground's own block, `minecraft:air` leaves the height to the ground.
The lines between the rings wander up and down by `wander_across` blocks over about `wander_along`
blocks of ground (each line on its own; 0 = level lines), and a ring's `edge_noise` (default 0.1;
0 = a clean edge) speckles the line above it.
The bank editor's "Copy rings" turns a classic style's rings into these. See `examples/05_rings_by_height.json`
and `examples/06_rings_only.json`.

## Scenery on the rings

A ring's `features` place scenery (rocks, logs, lily pads, flowers) at the sites the bank pass
samples: on the dry bank, on the bed under the water, and on the open water (which takes the `waterline`
ring's). The ring at a site is the one at its height, as the blocks are painted:

`"features": [ { "id": "streamsreflowing:rocks_stone", "chance": 40, "when": { "speed": ">= 0.4" } } ]`

`id` is a bank feature definition (the built-in ones are `streamsreflowing:rocks_stone`,
`streamsreflowing:lily_pads` and so on; see config/streamsreflowing/bank_features/README.md), or a file of
your own in that folder. `chance` is the percent of sites in the ring that try it; each site places one
piece at most. `when` takes the rule syntax plus two scenery-only properties: `below_fall` (1 in a
plunge pool, 0.5 just below it) and `depth` (blocks of water over the site, 0 on dry ground). A ring
whose blocks are all `minecraft:air` is scenery-only: it paints nothing and the other rings keep their
bands exactly as if it were not there. Under the water a piece is set on the bed, waterlogged where it can
hold water.

## Heaviness

Heavy pieces stay where the water is fast, light ones settle where it is slow. Every sediment block is
one of three classes:

| class | blocks | where it lies |
|---|---|---|
| heavy | gravel, cobblestone, stone-like rubble (stone, andesite, tuff, basalt...) | riffles, outer bends, the head of a point bar, a plunge pool's exit, steep headwaters, right at a mouth |
| medium | sand, red sand, and any block not in this table | point bars, junction bars, mid-channel bars, ordinary runs |
| light | clay, mud | only the stillest water: a little in a pool's deepest part, the tail of a point bar, lake beds, the thin strip over the bank of a slow lowland stream |

An entry can state its class: `{"block": "minecraft:packed_mud", "weight": 1, "heaviness": "light"}`. A mix
without the class a spot asks for gives its nearest class instead; a one-block style places that block
wherever sediment stays. The weights set the shares within a class.

The bed of running water gets only the loose blocks (no `surface`); a bank top out of the water keeps the
ground's own top, except where the water has just dropped fresh sediment. The blocks go where a river
really drops them, read from the same shaping that dug the channel:

- Bends: the fast water runs against the outer bank from just past the apex, so that bank is cut to the
  subsurface and gets no sediment. The point bar on the inner bank grows downstream of the apex: coarse
  at its head, fine at its tail. A slight wiggle leaves only a block or so along the inside edge.
- Pools and riffles: deep pools at bend apexes (coarse, with a little fine only in the stillest part),
  shallow gravel riffles at the crossings between bends; a straight reach alternates the two every six
  widths or so.
- Junctions: a scour hole where the flows meet, a bar just downstream on the smaller stream's side.
- Falls: the plunge pool is scoured to the subsurface; coarse pieces drop at its exit a little downstream.
- Mid-channel bars where a flat, wide reach builds its bed up to the water; coarse right at a mouth.
- Steep headwaters: mostly bare, small pools, almost no fines.
- Slow lowland reaches: at most a thin strip of the finest class just over the bank.

`deposit_fade` lets a few stray blocks trail off a deposit's edge.

## The climate

With `follows_climate` on (the default), the biome's rain and temperature nudge the style: wet places
keep a little more cover (roots hold the banks), more fine sediment and slightly narrower bars; dry places
have flashier floods (a little less cover, more wash, bars up to 40% wider and coarser); cold places keep
few fines. The style's own numbers stay in charge: cover moves by at most 0.06 and mobility by at most a
quarter.

## The two numbers

Both run from 0 to 1 with the usual look at 0.5 / 0.5.
- `sediment_cover`: 0 = no fresh sediment (the land's own top to the water, the bed scoured); 1 = bars on
  every bend about three times as wide and a fringe along the slack banks.
- `mobility`: 0 = the sediment stays mixed and spread evenly, nothing stripped; 1 = stripped on fast
  reaches and outer bends, piled only in slack water, sharply sorted by heaviness.
- Try 0.5 / 0.5 for temperate grassland, 0.0-0.1 / 0.8 for mountains and deserts, 0.6 / 0.25 for swamps.

## Which style a biome gets

1. Where it comes from, first: a file HERE beats any datapack or mod's style, which beats the mod's own
   built-in styles -- whatever the styles name. (A pack file that replaces a built-in style by its name
   counts as the pack's.)
2. Then, among the styles from that one place: a style naming the biome beats a tag style beats a
   catch-all; among tag styles, the one whose matching entry is the larger bracketed group wins.
3. `star` wins within a level.

Tags: every entry of `tags` is an alternative. `"tags": ["#c:is_swamp", ["#c:is_wet", "#c:is_hot"]]`
matches a swamp, or a biome that is both wet and hot. `exclude_tags` works the same way.
