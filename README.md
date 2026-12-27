# Swapped Unique Techs

An Age of Empires II: Definitive Edition mod. Everything is normal, except your Castle offers **your opponent's two unique techs instead of your own**. It works both ways.

Playing Mongols against Magyars? You get Corvinian Army and Recurve Bow. They get Nomads and Drill.

It's made for fun, not balance.

## How to play

1. **Download** this repository (green **Code** button, then **Download ZIP**) and unzip it.
2. **Copy the folder** into your local mods folder:
   - Windows: `C:\Users\<you>\Games\Age of Empires 2 DE\<long number>\mods\local\`
   - Linux (Steam): `<Steam library>/steamapps/compatdata/813780/pfx/drive_c/users/steamuser/Games/Age of Empires 2 DE/<long number>/mods/local/`
3. **Start the game** and check that the mod is enabled in the Mod Manager.
4. **Create a skirmish or lobby**, choose a custom map, and pick:
   - **Swapped Arabia**, or
   - **Swapped Megarandom**
5. **Play.** The chat tells you whose techs you got.

Pick your civs before you start. If both players have the same civ, nothing changes.

### Who swaps with whom

You always swap with an opponent, never an ally.

- **1v1:** you and your opponent.
- **Team games:** each player swaps with one opponent, in color order. With 1, 3, 5, 7 against 2, 4, 6, 8, that's 1 blue with 2 red, 3 with 4, 5 with 6, and 7 with 8.
- **Other teams:** the first color on one side swaps with the first on the other side, and so on.
- **Uneven teams:** anyone left without an opponent keeps their own techs.

### HyperRandom

[HyperRandom](https://www.ageofempires.com/mods/details/829/) is Zetnus's map, so it isn't included here. Subscribe to it in the game, then make your own swapped copy (needs Python 3):

```
python3 tools/wrap_map.py "<path to the HyperRandom .rms file>" "HyperRandom"
```

## What changes

Most techs are copied exactly as they are, even when they do nothing for you. There are two exceptions.

### 1. Techs built around a unique unit now work on yours

| Tech | From | What your unique unit gets |
|---|---|---|
| Corvinian Army | Magyars | Costs food instead of gold |
| Anarchy | Goths | Also trains at its natural building* |
| Marauders | Huns | Also trains at its natural building* |
| Logistica | Byzantines | Splash damage, if it fights in melee |
| First Crusade | Sicilians | 5 appear at each Town Center, up to 5 Town Centers |
| Coiled Serpent Array | Shu | More HP near each other and near spearmen |
| Red Cliffs Tactics | Wu | Fire damage to ships and buildings, if it's an archer |
| Royal Heirs | Ethiopians | -3 damage from mounted units |
| Paiks | Bengalis | Attacks 20% faster |
| Comitatenses | Romans | Trains 50% faster, with a charge attack |

\* Archers at the Archery Range, infantry at the Barracks, cavalry at the Stable, siege at the Siege Workshop. The Castle still trains them too.

### 2. Techs follow replacement units

Some civs have a different unit in place of a standard one. The tech goes to whichever you have.

| Techs | Units |
|---|---|
| Rocketry, Shinkichon, Thunderclap Bombs | Rocket Carts, or the Mangonel line |
| Counterweights, Northmen's Fury | Mangonel line, or Rocket Carts |
| Rocketry, Double Crossbow, Ballistas | Scorpions, or War Chariots |
| Hauberk, Szlachta Privileges, Vendel Legacy, Comitatenses | Knight line, or Hei Guang Cavalry |
| Ordonnance Companies | Mounted Crossbowmen, or the mounted archer your Archery Range trains |

### Left alone on purpose

- **Fabric Shields:** only Slingers and Champi Warriors, not your unique unit.
- **Double Crossbow:** only Scorpions and War Chariots, not your unique unit.
- **Cuman Mercenaries:** you and your allies get real Elite Kipchaks.
- **Gothikon:** only Varangian Guards, which few civs have.
- **Perfusion:** only speeds up the Barracks.
- **Elephant, camel and eagle techs:** they do nothing if you don't have those units.

## Status

Early version. Swapped Arabia, the swap and Coiled Serpent Array work in the game. Most of the other special rules above still need testing, and so does multiplayer.

Not supported: the Chronicles civs, which have four Castle techs each. Tooltips still show the original text, so Anarchy still mentions Huskarls.

Found a problem? Open an issue with the two civs, the tech, and what you saw.

More detail, including every tech and how the script works: [docs/DETAILS.md](docs/DETAILS.md)
