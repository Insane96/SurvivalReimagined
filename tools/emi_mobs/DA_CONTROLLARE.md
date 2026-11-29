# Da controllare alla fine (pagine dei mob)

Tutti i test in gioco e tutti i `?` delle pagine dei mob (ora in Field Guide), da fare insieme a fine lavoro. Ogni fase aggiunge qui i suoi. Dopo la verifica: correggere `pages_<fase>.py` (testi) o `extras.py` (matrice), poi rilanciare `run.sh` e `write_pages.py` con tutti i `pages_*.py` insieme.

## Test generali

- [x] Le descrizioni compaiono in Field Guide dopo la scansione (fase 1: 42 mob passivi; fase 2: 24 mob ostili; fase 3: 12 mob del Nether e dell'End, più Ender Dragon e Wither nei Bosses). Sono 80 chiavi `fieldguide.minecraft.<mob>.description`, tutti i mob sono nei tag `passive`/`neutral`/`hostile` di Field Guide. Fase 4: 47 mob di Naturalist (`fieldguide.naturalist.*`), che Field Guide mette in Animals/Monsters dalla `MobCategory`, senza tag. Fase 5: 8 mob di Vanilla Backport (`fieldguide.minecraft.*`: Camel Husk, Copper Golem, Creaking, Happy Ghast, Nautilus, Parched, Sulfur Cube, Zombie Nautilus), 3 di Ecologics e 2 di Supplementaries (Red Merchant, Plunderer). Il Copper Golem è `MISC` ma ha l'uovo, quindi dovrebbe comparire in Animals: controllare.
- [ ] I testi condivisi (riproduzione, vecchiaia, equini, zombie, scheletri) sono paragrafi in fondo alla descrizione giusta.
- [ ] Le descrizioni lunghe (Ender Dragon, Wither, Villager, Zombie Villager, Horse) scorrono bene e non vengono tagliate.
- [ ] Nessuna pagina dei mob rimasta in EMI (tolti i 78 file `*_spawn_egg.json` e le chiavi `emi.info.*_spawn_egg*` / `emi.info.survivalreimagined.mob.*`).
- [ ] La descrizione dell'advancement di EMI non parla più delle Spawn Egg (tolta l'ultima frase).
- [ ] Le descrizioni non elencano i cibi: dicono di cercare `#<mob>_food` in EMI (64 mob; Horse `#minecraft:horse_food`, perché `#horse_food` troverebbe anche lo Zombie Horse; Crab di Naturalist `#naturalist:crab_food`, perché `#crab_food` troverebbe anche il Coconut Crab; Zombie Nautilus `#nautilus_food`, stesso cibo del Nautilus). Ogni ricerca trova il tag giusto (controllato sugli ID). In gioco: la ricerca mostra i cibi e i nomi dei tag ("Deer Food"...) si vedono. I tag `survivalreimagined:<mob>_food` sono solo di riferimento per i mob col cibo fisso nel codice (Deer, Elephant, Mammoth, Hippo, Snail, Whale) o con un tag dal nome diverso (Bear, Black Bear, Butterfly, Lizard, Snake, Tortoise, Zebra, Mooshroom, Donkey, Mule, Trader Llama, Coconut Crab, Penguin; Squirrel ha la Honeycomb fissa nel codice, le Walnut lo attirano soltanto).

## `?` da verificare in gioco

### Fase 1 (passivi)

- [x] **Cat**: i villaggi abbandonati non ne generano (confermato). Dove compaiono vicino ai letti non interessa: resta omesso.
- [x] **Iron Golem**: i villager lo evocano ogni tanto (gossip vicino alla campana) e più spesso in pericolo; ISO non lo cambia. Scritto su Iron Golem e Villager.
- [x] **Mooshroom** (Mooshroom Tweaks `becomeBrownChance` 0.5): metà sono marroni (confermato, omesso: si vede in gioco).
- [x] **Mule**: nasce da Cavallo e Asino domati che si innamorano da soli (confermato, sistemato di recente in ISO).
- [ ] **Parrot** (Naturalist `parrot_flight`): il Bird è il `naturalist:bird` di Naturalist (tutte le specie), domato con il suo cibo lanciato a terra, che si siede in testa (`ParrotFlight.hasBirdOnHead`: un passeggero `Bird` del giocatore). Con un Parrot vanilla su ogni spalla e il Bird in testa, tenendo premuto salto in aria si sale lentamente (`LocalPlayerMixin`: +0.15 a tick fino a 0.22, azzera il danno da caduta). Scritto su Parrot e Bird ("fly slowly"): da testare.
- [x] **Snow Golem** (Quark `Snow Golem Player Heads`): droppa la testa del giocatore (confermato, scritto: un accenno anche se Quark ha già la sua pagina EMI).
- [ ] **Zombie Horse** (Vanilla Backport 1.2.2, codice): diventa `MobCategory.MONSTER` (`EntityTypeMixin`, quindi in Field Guide sta nei Monsters) e spawna con le regole dei mostri (al buio, di notte o nelle grotte) in Plains, Snowy Plains e savane, peso 5 (come la Witch: raro, per questo non se ne vedono). Con lo spawn naturale ha uno Zombie in sella con una Iron Sword (le lance sono spente). Brucia al sole se non ha l'armatura, che si consuma al posto suo; sparisce come un mostro finché non ci interagisci. Non si riproduce (`canFallInLove` false); senza cavaliere si doma come un cavallo (con un oggetto che non è il cibo si arrabbia), il Red Mushroom (`#zombie_horse_food`) lo cura e lo attira. In più Supplementaries `zombie_horse_inverse_conversion`: sotto Weakness, con una Golden Carrot torna un Horse. Tutto scritto. Da testare: la cura di Supplementaries, perché Vanilla Backport riscrive `mobInteract` dello Zombie Horse e l'inject di Supplementaries potrebbe non arrivarci (prova con `/summon` e `/effect`). L'utente non ne ha mai visti: lo spawn non dipende dalle lance (`has_spears` cambia solo l'arma dello Zombie) e l'opzione è arrivata con Vanilla Backport 1.2.2 (2026-10-23 nel pack). Controllare di notte in Plains/savane con `/neoforge entity list minecraft:zombie_horse` dopo aver girato un po'.

### Fase 2 (ostili)

- [x] **Creeper** (MPR `Better creeper lingering`): esplodendo lasciano la nuvola dei loro effetti (confermato). È vanilla, MPR ne cambia solo la grandezza in base all'esplosione: resta omesso.
- [ ] **Husk** (Vanilla Backport `has_camel_husks`): nei deserti cavalca un Camel Husk con un Parched dietro? (scritto; dal codice: il 10% degli Husk spawnati naturalmente, se c'è spazio)
- [x] **Guardian**: il danno magico di ISO ora è scritto "It deals magic damage".
- [x] **Phantom** (Bits and Balance `enableImprovedPhantoms`): per evitare conflitti con la presa di Enhanced AI le opzioni di trasporto sono spente (`enablePhantomDoubleDamage`, `enablePhantomAutoDrop`, `enablePhantomDropOnHit`, `enablePhantomSlowFallingOnHitDismount`); il Pickup era già spento. Resta solo la Slowness che si accumula ("slow you down more and more"); lo Slow Falling del testo è di Enhanced AI (`Slow falling duration`).
- [ ] **Tipped Arrow** (Bits and Balance `tippedArrowLingeringClouds`, anche `mobsEnabled`): la nuvola si forma, anche con le frecce degli scheletri, e la freccia torna normale (confermato). Resta da controllare che la pagina EMI `bitsandbalance_tipped_arrow.json` compaia su tutte le 42 frecce vanilla con effetto (stack con componenti `{"minecraft:potion_contents":...}`; quelle delle mod non la mostrano).

### Fase 3 (Nether, End, boss)

- [x] **Drago e Wither senza uovo**: risolto con Field Guide, le loro descrizioni sono nei Bosses (si sbloccano anche uccidendoli).
- [x] **Ender Dragon** (Progressive Bosses): con 1-3 Corrupted End Crystal parte il Drago vanilla. Da correggere in Progressive Bosses (il respawn deve fallire e droppare i cristalli): in `TODO.md`. La ricetta dei Corrupted End Crystal (un Dragon Egg -> 4 cristalli) cambia direttamente in Progressive Bosses: il testo "made with a Dragon Egg" resta valido.
- [x] **Elder Guardian** (Progressive Bosses): uccidendone uno, gli altri entro 64 blocchi (lo stesso Monumento) diventano più forti, con il suono (confermato). Quelli dei trial spawner dovrebbero essere esclusi ma non lo sono (il controllo esclude solo `SPAWNER`): in `TODO.md`.
- [x] **Shulker** (Enhanced AI): testo riscritto senza confronti. Armatura piena da chiuso, metà da socchiuso, poca da aperto; sotto metà vita spara socchiuso (quindi con più armatura), quasi morto resta chiuso se sei vicino (`EAIShulkerAttackGoal`); Levitation forte e breve. Tolto "doesn't shoot often": l'attesa tra i colpi è quasi quella vanilla.
- [x] **Wither Skeleton** (Enhanced AI MPR `wither_skeleton`): alcuni spawnano con l'arco e tirano frecce di Wither (confermato).

### Fase 4 (Naturalist)

Fonti: changelog di Naturalist 2.x e wiki di minecraft-guides.com (2026-10), controllati nel jar dove non coincidono.

- [ ] **Capybara**: per Naturalist si riproducono solo quelli domati. Con ISO `prevent_breeding` quelli selvatici si innamorano da soli e fanno figli? (scritto solo il testo condiviso)
- [ ] **Butterfly**: con ISO si innamorano da sole e lasciano un Caterpillar?
- [ ] **Whale**: aggiunta ai tag di riproduzione di ISO (`breedable_animals`, `prevent_breeding`), si innamora da sola. Nessun tag di vecchiaia. Il cibo è fisso nel codice: Cod, Salmon e Crab Meat, crudi o cotti (`survivalreimagined:whale_food`). Controllare che così diventi 'well fed'.
- [ ] **Mole, Lizard, Rhino**: nel codice non hanno `BreedGoal` (il changelog dice che il Mole si riproduce con gli Spider Eye): scritto "can't be bred".
- [ ] **Deer**: mangia le Apple (dalla wiki, nessun tag nella matrice)?
- [ ] **Firefly**: alla luce del sole sparisce (codice: `isSunBurnTick` -> `discard`), non brucia come diceva la wiki (1.x).
- [ ] **Dragonfly**: nutrita con Chorus Fruit sputa una nuvola di Instant Damage (codice, `mobInteract`).
- [ ] **Hippo**: attacca le barche (`HippoAttackBoatsGoal`) e segue i giocatori a terra (2.0.7).
- [ ] **Clam**: si prende il tesoro con click destro mentre è aperta (wiki)?
- [ ] **Ant**: lo Sugar le cura; le formiche di un formicaio piantato con la Queen Ant ti difendono.
- [ ] **Vulture**: attacca chi ha poca vita e tiene qualcosa in mano (codice: vita sotto i 3 cuori, mano principale non vuota). Il suo cibo è la Rotten Flesh fissa nel codice, che nel pack non esiste (ISO `cloth` la sostituisce con la Cloth in tutti i loot): tolti dal testo "picks up Rotten Flesh" e "unless it's already carrying Rotten Flesh".
- [ ] **Black Bear**: stesso testo del Bear (per il changelog è un clone).
- [ ] Le entità tecniche `naturalist:carried_food`, `dirt_trail`, `lizard_tail` non compaiono in Field Guide (MISC senza uovo); altrimenti metterle in `fieldguide:blacklisted`.
- [ ] Varianti (Bird, Snake, Tiger, Crab...) mostrate bene da Field Guide (Naturalist ha un suo provider di varianti).

### Fase 5 (Vanilla Backport, Ecologics, Supplementaries)

Fonti: i jar decompilati (Vanilla Backport 1.2.2, Ecologics 2.3.12, Supplementaries 4.1.4) e i loro config.

- [x] **Caterpillar** (Naturalist): nasce dalle Butterfly innamorate (wiki), poi diventa Chrysalis su un tronco. Scritto, vedi fase 4.
- [ ] **Camel Husk**: arriva con il 10% degli Husk spawnati naturalmente, con un Parched dietro (`HuskMixin`, non dipende da `has_camel_husks`). Senza cavalieri si sella e si cavalca, non si riproduce; sparisce come un mostro finché non ci interagisci. Il Rabbit's Foot lo cura?
- [ ] **Parched**: spawna nei biomi con la Desert Pyramid (`has_parched_skeletons`), non brucia al sole (`isSunBurnTick` false, quindi neanche il `Burn in sky light` di ISO) e le sue frecce danno Weakness.
- [ ] **Creaking**: sparisce all'alba (`do_creaking_hearts_work_on_day` false), come in vanilla?
- [ ] **Copper Golem**: con la mano vuota ti dà l'oggetto che trasporta; il fulmine gli toglie uno stadio di ossidazione. Gli Iron Golem gli regalano un Poppy (`OfferCopperGolemFlowerGoal`, omesso).
- [ ] **Happy Ghast**: si cura più in fretta sotto la pioggia o tra le nuvole; sta fermo con un giocatore sopra; al massimo 4 passeggeri.
- [ ] **Nautilus**: caccia i Pufferfish (`nautilus_hostiles`), carica chi lo colpisce, immune al veleno; si doma con il Pufferfish (1 su 3). Con ISO si innamora da solo (`breeds_alone`).
- [ ] **Zombie Nautilus**: brucia al sole se non ha l'armatura (che si consuma al posto suo); senza Drowned in sella si doma e si cavalca come il Nautilus? Non si riproduce.
- [ ] **Sulfur Cube**: non attacca; con un blocco dentro smette di girare, si spinge, si lega al guinzaglio e non sparisce; con il TNT esplode con Flint and Steel, fuoco o redstone; da ucciso si divide in due piccoli; le Slime Ball fanno crescere i piccoli.
- [ ] **Coconut Crab**: esce dal 20% dei Cocchi che si rompono cadendo dalle palme (spiagge). Con il Cocco addosso prende metà danno e reagisce; sotto metà vita il guscio si rompe (2 Coconut Slice) e scappa dai giocatori; un Cocco dato in mano glielo rimette.
- [ ] **Penguin**: resta incinta e partorisce dopo (`spawnChildFromBreeding` sovrascritto, niente `BabyEntitySpawnEvent`): con ISO si innamora da sola, ma niente fallimenti né gemelli (ora il testo dice solo che si innamora da sola: la pagina Breeding dell'Intro dice che chi fa le uova o resta incinta non fa mai gemelli e che solo le Turtle possono fallire). Più di 4 Penguin vicini danno Regeneration ai giocatori.
- [ ] **Alligator, Ostrich, Snail, Tortoise** (Naturalist): fanno le uova con `EggLayingBreedGoal`, che non lancia `BabyEntitySpawnEvent`, quindi niente fallimenti né gemelli di ISO: il testo dice che fanno le uova e la pagina Breeding dell'Intro copre il resto (prima dicevano "can fail and sometimes gives twins"). La Turtle vanilla ha un mixin apposta in ISO, questi no.
- [ ] **Squirrel**: solo nelle Plains (biome modifier di Ecologics). Le Walnut lo fanno fidare (1 su 3), poi raccoglie e pianta gli Alberelli; la Honeycomb è il cibo per la riproduzione.
- [ ] **Red Merchant**: arriva quando non arriva il Wandering Trader, più spesso con difficoltà locale alta e dopo il Drago (`RedMerchantSpawnerMixin`). Gli Evoker trasformano i Wandering Trader vicini in Red Merchant (sempre attivo, serve `mobGriefing`). Lancia Bombe a Zombie, raider e Zoglin.
- [ ] **Plunderer**: solo nei raid dal mare (Galleon spenti). Spada d'oro, usa i Cannoni vicini, a volte ha un Parrot in spalla.
- [x] Pagine EMI degli oggetti accorciate dove ripetevano il comportamento del mob (Harness, Dried Ghast, Nautilus Armor, Creaking Heart, Copper Chest, Sulfur Cube Bucket, Frogspawn, Sniffer Egg, Ant Hill, Lizard Tail, Quiver, Rotten Flesh, Parrot Eggs, Bee Nest). Tolti anche "fed Slimeballs"/"fed Torchflower Seeds" (con ISO non si fanno riprodurre a mano). Restano intere Copper Golem Statue (tutto sull'oggetto), Nether Star ed End Crystal (Wither e Drago si sbloccano in Field Guide anche uccidendoli). Tolta la conversione Skeleton Horse -> Zombie Horse di Supplementaries (pagina EMI `supplementaries_zombie_horse.json` e testo dello Zombie Horse): usa `Items.ROTTEN_FLESH` fisso nel codice (`SkellyHorseMixin`) e la Rotten Flesh nel pack non esiste. L'oggetto non si cambia da config, quindi `zombie_horse_conversion` è spento.
- [ ] Sulfur Cube Bucket: solo gli adulti si prendono col secchio e il blocco ingoiato resta (`saveToBucketTag`): controllare.

### Comportamenti vanilla aggiunti (regola del 2026-11-28)

I testi ora spiegano anche il comportamento base, come per chi non ha mai giocato. Le frasi vanilla sono date per buone: controllare quelle che una mod del pack potrebbe cambiare.

- [ ] **Wolf**: si doma con un Bone (ISO non cambia la domatura?).
- [ ] **Cat**: a volte porta un regalo al risveglio.
- [ ] **Dolphin**: dandogli un pesce porta a un tesoro vicino.
- [ ] **Chicken**: un Egg lanciato a volte fa nascere un pulcino (ISO lo rende più raro: scritto "sometimes").
- [ ] **Zombie**: sott'acqua diventa un Drowned; su Hard sfonda le porte di legno.
- [ ] **Skeleton**: nella Powder Snow diventa uno Stray.
- [ ] **Spider / Cave Spider**: attaccano solo al buio, se non li colpisci (Enhanced AI Targeting non lo cambia?).
- [ ] **Enderman**: una Carved Pumpkin in testa permette di guardarlo; acqua e pioggia lo feriscono; schiva le frecce.
- [ ] **Piglin**: non attacca chi indossa un pezzo d'armatura d'oro, si arrabbia se apri casse o scavi oro vicino, baratta i Gold Ingot; nell'Overworld diventa Zombified Piglin.
- [ ] **Hoglin**: Warped Fungus, Nether Portal e Respawn Anchor lo spaventano.
- [ ] **Elder Guardian**: dà Mining Fatigue ai giocatori vicini (Progressive Bosses `Adventure` false: resta vanilla).
- [ ] **Wither Skeleton**: a volte droppa la testa (c'è ancora nel loot di ISO, controllato nel jar).

## Field Guide (le pagine dei mob si spostano lì)

- [x] A capo e testi lunghi (Zombie) si vedono bene, le nostre chiavi battono le descrizioni del mod.
- [x] Griglia dei drop: legge solo le loot table, non i global loot modifier (Zombie mostra la Rotten Flesh invece della Cloth di ISO). Spenta (`disableLootDisplay: true`): i drop utili vanno nei testi.
- [x] Griglia dei biomi: richiede Immersive Overlays (tolta). Spenta (`disableBiomeDisplay: true`): i biomi restano nei testi.
- [ ] Guardian non scansionabile nel test (probabilmente TeamViewer): riprovare.
- [ ] Tutti i mob (Animals, Monsters, Bosses) sbloccabili sia con il cannocchiale sia uccidendoli: `fieldguide:kill_to_unlock` è svuotato (`replace: true`, il client non lascia scansionare i mob nel tag) e le categorie `fieldguide:animals`, `monsters` e `bosses` sono sovrascritte (`replace: true`, che svuota solo le voci: icona, ordine e `group_by` restano quelli della mod) con `unlock` `triggers: [scan, kill]`. Controllare che uccidere un animale o un mostro sblocchi la voce (con il toast) e che i raggruppamenti delle categorie siano rimasti. Le varianti dei boss (Armored, Summoner, Ultimate, Corrupted) si sbloccano solo uccidendoli: il livello è solo sul server.
- [ ] **Wither di Progressive Bosses**: ogni Wither vanilla diventa `progressivebosses:wither` (`WitherFeature.onVanillaWitherSpawn`), quindi la descrizione è passata a `fieldguide.progressivebosses.wither.*`, `progressivebosses:wither` è nel tag `fieldguide:bosses` (e `hostile`) e `minecraft:wither` è in `fieldguide:blacklisted`. Controllare: nei Bosses c'è un solo Wither, con la descrizione, e si sblocca uccidendolo; nei Monsters non compare. Il Wither Minion (`progressivebosses:wither_minion`) è nei Monsters con la sua descrizione.
- [ ] **Suggerimenti** (`fieldguide.<ns>.<mob>.hint`): le voci bloccate mostrano dove vive il mob (prima frase della descrizione o `HINTS` nei `pages_*.py`) e "Observe it with a Spyglass or defeat it to discover more." al posto del testo di Field Guide; quelli delle varianti "Observe one with a Spyglass or defeat one…", o solo "Defeat one…" per le varianti dei boss.
- [ ] **Varianti** (`datapacks/survivalreimagined/data/survivalreimagined/fieldguide/variants/`): Field Guide le riconosce dai dati dell'entità, sul client quando la scansioni (`ClientCategoryManager`, solo i dati sincronizzati: equipaggiamento, nome, `powered`) e sul server quando la uccidi (tutti i dati, anche `NeoForgeData`). Una voce già sbloccata sblocca la variante con qualsiasi trigger. Da provare:
  - Zombie, Zombie Villager, Drowned: Miner (Wooden Pickaxe nella mano sinistra, preset MPR `miner_mobs`), Fisher (Fishing Rod), Pearler (Ender Pearl; quando le finisce torna normale). Husk solo Fisher e Pearler. Il confronto non guarda la mano: uno zombie con un Wooden Pickaxe nella mano destra conterebbe come Miner.
  - Wither Skeleton: Archer (Bow).
  - Creeper: Angry (`CustomName` `"Angry Creeper"`, il JSON del nome deve combaciare esatto) e Charged (`powered:1b`).
  - Wither: Armored, Summoner, Ultimate (`NeoForgeData.progressivebosses.lvl` 1-3), uccidendoli.
  - Ender Dragon: Corrupted (`NeoForgeData.progressivebosses.dragon.level` 4b, dal nome della feature `Dragon`): controllare il percorso con `/data get entity @e[type=ender_dragon,limit=1] NeoForgeData`.
  - **Normal**: ogni mob con varianti ha anche la variante `normal` (nome "Normal", descrizione del mob, senza chiave sua). Per Wither e Drago è il livello 0 (`lvl:0`, `dragon.level:0b`) ed è la prima; per gli altri ha NBT `{}` ed è l'ultima del file, così prende i mob che non combaciano con le altre (Field Guide prende la prima che combacia e mostra le varianti nell'ordine del file, quindi Normal è in fondo). Prima Skeleton, Stray, Bogged, Parched, Wither Skeleton e il Drago avevano una sola variante e Field Guide non ne mostrava nessuna (`getVariants` scarta le liste di un elemento): ora devono avere i pulsanti per cambiare variante. Controllare che scansionando uno zombie normale si sblocchi Normal, e che cambiando variante nella pagina da Miner a Normal il piccone sparisca (il datapack unisce `{}` ai dati, ma la pagina usa un'entità nuova per ogni variante). Scansionando un Wither o il Drago non si sblocca nessuna variante (il livello è solo sul server).
  - Ogni variante ha nome (dall'ID: "Miner"), descrizione (testo della variante più quella del mob) e suggerimento. Controllare se le varianti contano per completare la categoria (`unlockAllVariants` false).
  - Leader (Zombie, Husk, Drowned, Zombie Villager, Skeleton, Stray, Bogged, Parched): stendardo nero in testa (`ArmorItems`), dal preset MPR del pack `leaders.json`, che dà anche l'armatura (il `Leader banner` di Enhanced AI è spento perché lo fa il preset).
- [ ] Mob delle mod (Naturalist, Ecologics, Vanilla Backport) renderizzati bene.
- [ ] **Intro** (`datapacks/survivalreimagined/data/fieldguide/fieldguide/categories/intro.json`, testi in `pages_journal.py`): 5 pagine `virtual_entry` di tipo `tutorial` (file scritto da `write_pages.py`): The Field Guide sbloccata da subito (`unlocked_by_default`, controllare che non dia un toast all'ingresso); Breeding e Aging scansionando o uccidendo un animale con quel testo condiviso, Stronger Monsters uno zombie, scheletro, Creeper o ragno (`trigger_on` con `triggers: [scan, kill]`: controllare che basti un mob qualsiasi della lista e che l'uccisione funzioni); Tiredness al primo effetto Tired (advancement nascosto `survivalreimagined:fieldguide/tiredness_page`, funzione `fieldguide grant @s only survivalreimagined:tiredness`: controllare che non scriva in chat). Da bloccate mostrano il loro suggerimento. Controllare le icone (texture del Spyglass, Wheat, Clock, Phantom Membrane e lo zombie di Field Guide) e i testi. Le pagine degli animali ora dicono solo "It falls in love on its own (see Breeding). Its life is long (see Aging).".
- [ ] **Composite** (`datapacks/survivalreimagined/data/survivalreimagined/fieldguide/composites/naturalist.json`): Bear con Black Bear (`naturalist:bear`, varianti Brown e Black) e Desert con Jungle Scorpion (`survivalreimagined:scorpion`, nome "Scorpion", varianti Desert e Jungle). Da provare: una sola voce per coppia, scansionarne uno sblocca la voce e la sua variante, l'altro resta da scoprire, ogni variante mostra il mob giusto e la descrizione del suo mob (ripiego di `ClientTextManager` sul mob della variante), i suggerimenti delle varianti e quello della voce. Llama e Trader Llama non raggruppati: Field Guide mostra i colori del Llama come varianti, che quelle del composite sostituirebbero.
- [ ] Blocchi e item: si reintegrano in Field Guide dopo i mob. Per ora la categoria Plants è nascosta (`datapacks/survivalreimagined/data/fieldguide/fieldguide/categories/plants.json`, `"hidden": true`) e `mushroom_collector` è disattivato (`neoforge:false`): da riattivare insieme. Il nome resta Field Guide.
- [ ] Spawn egg nascoste in EMI (`assets/emi/index/stacks/survivalreimagined_spawn_eggs.json`, filtro `/_spawn_egg$/`): controllare che spariscano tutte (anche quelle delle mod) e nient'altro.
- [x] Vita e armatura nella pagina restano: sono i valori base (copia del mob sul client, senza i bonus di MPR, Enhanced AI e Progressive Bosses) e non c'è un'opzione per nasconderle.
- [x] Tolte le pagine `emi:info` dei mob; `write_pages.py` scrive le chiavi `fieldguide.*` (testi e testi condivisi in un'unica chiave, un paragrafo ciascuno). Tolte anche le voci di prova di Creeper e Zombie.
- [x] Descrizione dell'advancement di EMI: tolta la frase sulle Spawn Egg.
- [ ] Item: Field Guide supporta anche voci per item (`obtain`/`eat`, strategie `items`/`food`/`mod_items`), per ora restano in EMI. `disableObtainUnlocks` resta `false`.
- [x] Condivisione: niente sblocco per tutto il server (`entryScanCommands` con `fieldguide grant @a` era l'alternativa, i team non sono supportati).

### Advancement di Field Guide

- [ ] `fieldguide:root` (si ottiene con il Spyglass nell'inventario): descrizione riscritta in `en_us.json` ("Get a Spyglass and look at mobs through it to add them to your Field Guide, opened with B"). Controllare in gioco; se si aggiungono blocchi, citarli.
- [x] Field Guide sposta il vanilla `minecraft:adventure/spyglass_at_parrot` (e con lui Ghast e Drago) sotto `fieldguide:root`: lasciato lì, va bene col tema del Spyglass.
- [x] `mushroom_collector` (4 funghi giganti): disattivato finché Plants è nascosta.
- [ ] `animal_expert` / `monster_hunter` (completare la categoria). Dal codice (`AutoPopulateRegistry`): Animals = ogni entità registrata non `MONSTER` (le `MISC` solo con uovo), Monsters = le `MONSTER`, boss esclusi. Giant e Illusioner sono già nel blacklist del mod; i 7 mob di Quark (Crab, Forgotten, Foxhound, Shiba, Stoneling, Toretoise, Wraith), registrati anche con `mobs = false`, sono in `datapacks/survivalreimagined/data/fieldguide/tags/entity_type/blacklisted.json`. Controllare in gioco che non compaiano più e che nelle categorie restino solo i nostri 140. I 100 XP di ricompensa diventano 4 smeraldi tramite ISO (`Advancement experience per emerald` 25, vale per tutti gli advancement).
- [ ] `survivalreimagined:fieldguide/boss_expert` "Who's the Boss Now?" (nuovo): completare i Bosses (`fieldguide:category_completed`, `fieldguide:bosses`), figlio di `fieldguide:first_discovery`, 100 XP come gli altri due (4 smeraldi).
- [x] Gli altri (`first_discovery`, `enderman_scan`, `invisible_scan`, `gem_alert`, `let_him_cook`, `quick_review`) e i titoli di `animal_expert`/`monster_hunter`: tono ok, restano così.

## Frasi al limite dello stile (numeri/statistiche)

Riviste con l'utente. Poi tolti tutti i confronti con la vanilla ("swims faster", "bigger", "hits less hard", "lays eggs less often"...): restano solo i confronti interni al pack (tra mob, varianti, condizioni). Vex, Vindicator, Drowned, Shulker, Rabbit e gli altri di questa lista sono stati riscritti di conseguenza.

- [x] Rabbit: "It takes less fall damage"
- [x] Zombie Horse: "Tougher but slower than a Horse"
- [x] Llama, Trader Llama: "Some carry more than others"
- [x] Horse: "steps up two blocks without jumping"
- [x] Spider, Cave Spider: "barely takes fall damage"
- [x] Vindicator: "It hits less hard"
- [x] Vex: "It's bigger but dies quickly"
- [x] Guardian: "smaller and much weaker"
- [x] Drowned: "Its Trident hits less hard"
- [x] Elder Guardian: "tougher, quicker to attack"
- [x] Shulker: "It's armored even while open", "Levitation is much stronger and shorter"
- [x] Ender Dragon: "Hitting it in flight hurts it more than when it's perched, and explosions hurt it less"
- [x] Wither: "the Ultimate does all of this and hits harder"
- [x] Giant Isopod, Snail, Tortoise: "taking less damage" (Tortoise anche "barely knocked back")
- [x] Lizard, Tortoise: "Tamed ... get tougher"
- [x] Jungle Scorpion: "Bigger than the Desert Scorpion"
