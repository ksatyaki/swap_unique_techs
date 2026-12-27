# Swapped Unique Techs: the details

This covers every rule, how the script works, and how to change it. To just play, see the [README](../README.md).

## The rules

1. Each player's Castle offers their opponent's two unique techs. Their own two are gone. Allies never swap with each other.
2. A tech is copied exactly as it is: name, icon, cost, research time and effect. If it does nothing for the new owner, that's fine.
3. **Exception 1:** a tech built around the original civ's unique unit works on the new owner's unique unit.
4. **Exception 2:** a tech that names a standard unit also works on the unit that replaces it in some civs, and the other way round.
5. Mirror matches and Chronicles civs are unchanged.

The goal is fun, not balance. Agree any new exception with the owner first: the obvious choice was wrong more than once.

### Decisions already made

| Case | Decision |
|---|---|
| Fabric Shields (game files call it "Couriers") | Only Slingers and Champi Warriors, not the unique unit |
| Double Crossbow | Scorpions and War Chariots, not the unique unit. Khmer keep it on Ballista Elephants in a mirror, because nothing is swapped |
| Royal Heirs, Paiks, Comitatenses | Units they name, plus the unique unit |
| Logistica | Unique unit only if it fights in melee. Units that throw or shoot are out, even if the game counts them as infantry or cavalry |
| Red Cliffs Tactics | Unique unit only if it's an archer: foot, mounted or gunpowder |
| Ordonnance Companies | Mounted archers trained at the Archery Range, never the unique unit |
| Cuman Mercenaries | Original effect: real Elite Kipchaks for the whole team |
| Gothikon | Varangian Guards only, so it does nothing for most civs |
| Perfusion | Barracks only, even if the unique unit trains elsewhere |
| Eagle Warriors and Champi Warriors | Not treated as replacements for each other |
| Elephant, camel and eagle techs | Copied as they are |

### Who gets which building (Anarchy and Marauders)

The building comes from the unit's class in the game data. The unique unit still trains at the Castle.

| Building | Civs |
|---|---|
| Archery Range | Armenians, Bengalis (ranged Ratha), Berbers, Britons, Burmese, Chinese, Cumans, Italians, Koreans, Mayans, Mongols, Muisca, Spanish, Tupi, Turks, Vietnamese, Wu |
| Barracks | Aztecs, Celts, Danes, Dravidians, Ethiopians, Franks, Goths, Gurjaras, Hindustanis, Incas, Japanese, Khitans, Malay, Malians, Poles, Saxons, Shu, Sicilians, Teutons, Vikings |
| Stable | Bengalis (melee Ratha), Bulgarians, Burgundians, Byzantines, Georgians, Huns, Jurchens, Lithuanians, Magyars, Mapuche, Persians, Romans, Saracens, Slavs, Tatars, Varangians, Wei |
| Siege Workshop | Bohemians, Khmer, Portuguese |

The Archery Range list is also who gets the unique unit part of Red Cliffs Tactics.

### Who gets splash damage from Logistica

A unit counts as melee if it has no projectile in the game data.

- **Melee, gets it:** Aztecs, Bengalis (melee Ratha), Bulgarians, Burgundians, Celts, Danes, Dravidians, Ethiopians, Georgians, Goths, Hindustanis, Huns, Incas, Japanese, Jurchens, Khitans, Lithuanians, Magyars, Malay, Mapuche, Persians, Poles, Romans, Saxons, Shu, Sicilians, Slavs, Tatars, Teutons, Vikings, Wei
- **Infantry or cavalry that throws, doesn't:** Franks (Throwing Axeman), Gurjaras (Chakram Thrower), Malians (Gbeto), Saracens (Mameluke), Varangians (Jarl)
- **Archers and siege, don't:** everyone else

### Who has replacement units

| Standard unit | Replacement | Civs with the replacement |
|---|---|---|
| Mangonel line | Rocket Carts | Chinese, Jurchens, Khitans, Koreans |
| Scorpions | War Chariots | Shu |
| Knight line | Hei Guang Cavalry | Shu, Wei, Wu |
| Mounted Crossbowmen | Cavalry Archers and others | Every civ except the 15 with Mounted Crossbowmen and the 5 with no mounted archers (Aztecs, Incas, Mayans, Muisca, Tupi) |

## All 112 techs

The number is the tech's ID in the game data.

| Civ | Castle Age tech | Imperial Age tech | Changes for the new owner |
|---|---|---|---|
| Armenians | Cilician Fleet (922) | Fereters (921) | None |
| Aztecs | Atlatl (460) | Garland Wars (24) | None |
| Bengalis | Paiks (833) | Mahayana (834) | **Paiks:** also works on your unique unit |
| Berbers | Kasbah (578) | Maghrebi Camels (579) | None |
| Bohemians | Wagenburg Tactics (784) | Hussite Reforms (785) | **Hussite Reforms:** gold cost stops at 0; Burmese and Teutons keep their discounts |
| Britons | Yeomen (3) | Warwolf (461) | None |
| Bulgarians | Stirrups (685) | Bagains (686) | None |
| Burgundians | Burgundian Vineyards (754) | Flemish Revolution (755) | None |
| Burmese | Manipur Cavalry (627) | Howdah (626) | None |
| Byzantines | Greek Fire (464) | Logistica (61) | **Greek Fire:** hidden follow-up passed on<br>**Logistica:** also gives your unique unit splash damage, if melee |
| Celts | Stronghold (482) | Furor Celtica (5) | None |
| Chinese | Great Wall (462) | Rocketry (52) | **Rocketry:** also works on the Mangonel line and War Chariots; hidden follow-up passed on |
| Cumans | Steppe Husbandry (689) | Cuman Mercenaries (690) | None |
| Danes | Hamask (1484) | Northmen's Fury (1483) | **Northmen's Fury:** range bonus also works on Rocket Carts |
| Dravidians | Medical Corps (831) | Wootz Steel (832) | None |
| Ethiopians | Royal Heirs (574) | Torsion Engines (575) | **Royal Heirs:** also works on your unique unit |
| Franks | Ordonnance Companies (1496) | Chivalry (493) | **Ordonnance Companies:** also works on Cavalry Archers, Elephant Archers, Xianbei Raiders and Bolas Riders |
| Georgians | Svan Towers (923) | Aznauri Cavalry (924) | **Svan Towers:** hidden follow-up passed on |
| Goths | Anarchy (16) | Perfusion (457) | **Anarchy:** your unique unit also trains at its natural building |
| Gurjaras | Kshatriyas (835) | Frontier Guards (836) | **Kshatriyas:** hidden follow-up passed on |
| Hindustanis | Grand Trunk Road (506) | Shatagni (507) | None |
| Huns | Marauders (483) | Atheism (21) | **Marauders:** your unique unit also trains at its natural building |
| Incas | Andean Sling (516) | Fabric Shields (517) | None |
| Italians | Silk Road (499) | Pirotechnia (902) | None |
| Japanese | Yasama (484) | Kataparuto (59) | None |
| Jurchens | Fortified Bastions (996) | Thunderclap Bombs (997) | **Thunderclap Bombs:** also works on the Mangonel line: they explode when destroyed, and every stone explodes on impact |
| Khitans | Lamellar Armor (1006) | Ordo Cavalry (1007) | None |
| Khmer | Tusk Swords (622) | Double Crossbow (623) | **Double Crossbow:** also works on War Chariots |
| Koreans | Eupseong (486) | Shinkichon (445) | **Shinkichon:** also works on the Mangonel line |
| Lithuanians | Hill Forts (691) | Tower Shields (692) | None |
| Magyars | Corvinian Army (514) | Recurve Bow (515) | **Corvinian Army:** your unique unit costs food instead of gold |
| Malay | Thalassocracy (624) | Forced Levy (625) | **Thalassocracy:** hidden follow-up passed on<br>**Forced Levy:** gold cost stops at 0 |
| Malians | Tigui (576) | Farimba (577) | None |
| Mapuche | Malon (1379) | Butalmapu (1380) | None |
| Mayans | Hul'che Javelineers (485) | Holcans (4) | None |
| Mongols | Nomads (487) | Drill (6) | **Nomads:** hidden follow-up passed on |
| Muisca | Herbalism (1365) | Huaracas (1366) | None |
| Persians | Kamandaran (488) | Citadels (7) | **Kamandaran:** gold cost stops at 0<br>**Citadels:** hidden follow-up passed on |
| Poles | Szlachta Privileges (782) | Lechitic Legacy (783) | **Szlachta Privileges:** also works on Hei Guang Cavalry |
| Portuguese | Circumnavigation (1404) | Arquebus (573) | None |
| Romans | Ballistas (883) | Comitatenses (884) | **Ballistas:** also works on War Chariots<br>**Comitatenses:** also works on your unique unit and Hei Guang Cavalry |
| Saracens | Bimaristan (28) | Counterweights (454) | **Counterweights:** also works on Rocket Carts |
| Saxons | Clerical Recruitment (1491) | Shield Wall (1464) | None |
| Shu | Coiled Serpent Array (1070) | Bolt Magazine (1069) | **Coiled Serpent Array:** also works on your unique unit |
| Sicilians | First Crusade (756) | Hauberk (757) | **First Crusade:** your unique unit appears instead of Serjeants<br>**Hauberk:** also works on Hei Guang Cavalry |
| Slavs | Detinets (455) | Druzhina (513) | None |
| Spanish | Inquisition (492) | Supremacy (440) | None |
| Tatars | Silk Armor (687) | Timurid Siegecraft (688) | None |
| Teutons | Ironclad (489) | Crenellations (11) | None |
| Tupi | Caciques (1392) | Curare (1393) | None |
| Turks | Sipahi (491) | Artillery (10) | None |
| Varangians | Vendel Legacy (1473) | Gothikon (1474) | **Vendel Legacy:** also works on Hei Guang Cavalry |
| Vietnamese | Chatras (628) | Paper Money (629) | **Paper Money:** hidden follow-up passed on |
| Vikings | Chieftains (463) | Bogsveigar (49) | None |
| Wei | Tuntian (1061) | Ming Guang Armor (1062) | None |
| Wu | Red Cliffs Tactics (1080) | Sitting Tiger (1081) | **Red Cliffs Tactics:** also works on your unique unit, if it is an archer |

## Clashes found and handled

Every pairing of the 56 civs was checked against the game data.

- **Gold below zero.** Kamandaran, Forced Levy and Hussite Reforms subtract a fixed amount of gold. Mayans, Portuguese, Goths and Burmese already pay less, so the price would go negative. Gold is set to 0 instead. Burmese and Teutons also keep their Monastery discounts under Hussite Reforms.
- **Hidden follow-ups.** Some techs have a second, invisible part that needs one more tech, such as Thalassocracy with Fletching. The game ties these to the original tech's ID, so they would stay with the old owner. The script switches them off there and applies them for the new owner. They belong to Greek Fire, Citadels, Nomads, Thalassocracy, Kshatriyas, Paper Money, Svan Towers and Rocketry.
- **Wrong units.** Anarchy, Marauders and First Crusade would hand out real Huskarls, Tarkans or Serjeants. Their original effect is replaced by an empty one, and the script does the work.
- **Existing second buildings.** Konniks also train at the Krepost and Serjeants at the Donjon. The script adds a new training slot instead of reusing theirs.
- **Wrong IDs in the game's civ list.** `civilizations.json` has the wrong elite unit for Berbers and Bulgarians, and the wrong techs for Italians. The generator reads the elite unit from its upgrade tech and has a fixed entry for Italians.

## How it works

A custom map loads the script with `#includeXS`, then includes the game's own map, so the map stays up to date with patches. A data mod alone can't do this, because its civ data is fixed and doesn't know who you're playing against.

1. **`SutSwap`** runs once, 1 second into the game. It pairs opponents, then rewrites each player's own two techs to look and act like their opponent's. The civ already owns those techs, so nothing needs unlocking.
2. **`SutWatch`** runs every second. When a swapped tech is researched (`xsGetTechState`), it applies the special rules once. After that it waits for the hidden follow-ups.

In the chat, "Player 1 now has the unique techs of player 2" means the swap ran. "Unique unit rule applied for player 1" means a unique unit rule ran after research. Set `cSutShowRules` to 0 in `tools/logic.xs` to hide the second one. The numbers are the game's player numbers, which may not match the colors.

### Pairing

`SutPairOpponents` goes through the players in color order and pairs each one with the next free player who isn't an ally. With odd colors against even colors that gives 1-2, 3-4, 5-6 and 7-8. With 1 to 4 against 5 to 8 it gives 1-5, 2-6, 3-7 and 4-8. In a free-for-all it gives 1-2, 3-4 and so on. Anyone left over keeps their own techs.

### Files

| File | What it is |
|---|---|
| `resources/_common/random-map-scripts/` | The maps |
| `resources/_common/xs/swap_unique_techs.xs` | The finished script. **Generated, don't edit** |
| `tools/logic.xs` | The hand-written part of the script |
| `tools/generate.py` | Reads tech and unit data from the game and builds the finished script |
| `tools/wrap_map.py` | Makes a swapped copy of any other map |
| `info.json` | Mod name and description for the Mod Manager |

### Rebuilding

Do this after editing `tools/logic.xs`, and after every game patch that changes units or techs. It needs Python 3.8 or newer and nothing else.

```
python3 tools/generate.py "<AoE2DE folder>/resources/_common"
```

The script stops with an error if the game's data no longer looks as expected. Check the result with `git diff`: an unexpected change usually means the patch changed a tech.

### Changing a rule

- **Copy a tech's bonus to the unique unit:** add it to `TECH` and `COPY_UNIQUE` in `generate.py`, and to `SutHasUniqueRule` in `logic.xs`.
- **Add a replacement unit:** add it to `REPLACEMENTS` in `generate.py`.
- **Anything else:** add it to `SutRunRule` in `logic.xs`.

Before adding a rule, read the tech's in-game text and check its effect in the data. Internal names can be outdated, and some techs already list more units than their text says.

### Things worth knowing about XS

- `xsGetTechState(techId, playerId)` takes the tech first. Most other functions take the player first.
- For attack and armor, adding or multiplying uses `class * 256 + amount`. Setting uses a different factor, so the script never sets them.
- Extending `cTrainLocationsTotalNum` copies the last training slot. `cTrainLocationsEntryMod` picks which slot later changes apply to, so set it back to 0 afterwards.
- A bonus can sit on the projectile instead of the unit. Thunderclap Bombs changes projectile 1906, not only the Rocket Cart, so check what the replacement unit fires, and what Chemistry turns that into.
- One syntax error stops the whole script, so test after every change.

The [UGC Guide](https://ugc.aoe2.rocks/) documents the functions. `Constants.xs` and `Effects.xs` in the game's `resources/_common/xs` folder show how the game uses them.

## What needs testing

Confirmed in the game on December 27, 2026: Swapped Arabia loads, the swap works, Coiled Serpent Array works on Genoese Crossbowmen, and Mangonels explode when destroyed under Thunderclap Bombs.

- [x] **Loading:** Swapped Arabia starts, with one chat line per player
- [ ] **Basics, Mongols vs Magyars:** names, icons and costs are right, and each tech does what it says
- [x] **Coiled Serpent Array, Italians vs Shu:** Genoese Crossbowmen gain HP in a group
- [ ] **Anarchy, Mongols vs Goths:** Mangudai train at the Archery Range and the Castle, with no Huskarls
- [ ] **Anarchy, Bulgarians vs Goths:** Konniks still train at the Krepost
- [ ] **Corvinian Army, Mongols vs Magyars:** Mangudai cost wood and food. They have no food cost normally, so the game may ignore this
- [ ] **Logistica, Celts vs Byzantines:** Woad Raiders deal splash damage. **Franks vs Byzantines:** Throwing Axemen don't
- [ ] **Thunderclap Bombs, Britons vs Jurchens:** Mangonel stones explode on impact, before and after Chemistry
- [ ] **Shinkichon, Britons vs Koreans:** Mangonels fire extra projectiles
- [ ] **Hauberk, Wei vs Sicilians:** Hei Guang Cavalry gain armor
- [ ] **Kamandaran, Mayans vs Persians:** Archers cost 0 gold
- [ ] **Thalassocracy, Britons vs Malay:** Harbors gain range with Fletching
- [ ] **Swapped Megarandom** loads
- [ ] **4v4:** each player swaps with the right opponent, also when the teams aren't odd against even
- [ ] **Multiplayer:** other players get the map and script from the lobby

## Known gaps

- Tooltips show the original text. The game has `xsSetTechDescription`, so this could be fixed later.
- Mangonels under Thunderclap Bombs use the Rocket Cart's explosion and wreck, so they may look odd when destroyed.
- The AI doesn't know its techs have changed, so it may research them at odd times.

## Publishing

1. Zip only `resources` and `info.json`. Leave out `.git`, `tools` and `docs`.
2. Upload it from the in-game Mod Manager or the Age of Empires mods website.
3. Don't include converted community maps, such as HyperRandom, without the author's permission. Git ignores `Swapped HyperRandom*.rms` for this reason.
