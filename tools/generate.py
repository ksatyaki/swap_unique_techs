#!/usr/bin/env python3
"""Build resources/_common/xs/swap_unique_techs.xs from the game's own data.

Usage: python3 tools/generate.py "<AoE2DE>/resources/_common"
Run again after a game patch. Edit tools/logic.xs, not the generated file.
"""
import json, struct, sys, zlib
from pathlib import Path

U = struct.unpack_from
CASTLE_BUTTON, IMPERIAL_BUTTON = 7, 8
# civilizations.json lists the wrong pair for Italians; their tech tree has these.
OVERRIDES = {19: (499, 902)}

# Where a unit "naturally" trains, from its unit class in the game data.
BARRACKS, RANGE, STABLE, WORKSHOP = 12, 87, 101, 49
BUILDING_BY_CLASS = {0: RANGE, 23: RANGE, 36: RANGE, 44: RANGE,  # archers, mounted and gunpowder
                     6: BARRACKS, 12: STABLE, 13: WORKSHOP, 55: WORKSHOP}
BUILDING_OVERRIDES = {1120: WORKSHOP}  # Ballista Elephant is classed as cavalry
RATHA_MELEE = 1738                     # second unique unit form that the Castle trains

TECH = dict(Anarchy=16, Marauders=483, Corvinian=514, Logistica=61, FirstCrusade=756, CoiledSerpent=1070,
            RedCliffs=1080, RoyalHeirs=574, Paiks=833, Comitatenses=884, Rocketry=52, Shinkichon=445,
            Thunderclap=997, Counterweights=454, NorthmensFury=1483, DoubleCrossbow=623, Ballistas=883,
            Hauberk=757, Szlachta=782, VendelLegacy=1473, Ordonnance=1496, Kamandaran=488, ForcedLevy=625,
            HussiteReforms=785)

# Techs whose stat changes for the original unique unit also go to the new owner's unique unit.
COPY_UNIQUE = ["RoyalHeirs", "Paiks", "Comitatenses"]

# Replacement units get the stat changes of the unit they replace: {original unit: [replacements]}.
# No civ can train both sides of a pair, so nobody gets anything extra.
ROCKET_TO_MANGONEL = {1904: [280], 1907: [550, 588]}
# The rocket itself explodes on impact. A mangonel fires one main stone (656) and smaller ones (369),
# which Chemistry turns into 658 and 468.
ROCKET_TO_STONES = {1906: [656, 658, 369, 468]}
MANGONEL_TO_ROCKET = {280: [1904], 588: [1907]}
SCORPION_TO_CHARIOT = {279: [1962, 1980]}            # both War Chariot modes
KNIGHT_TO_HEI_GUANG = {38: [1944], 569: [1946]}
MOUNTED_ARCHERS = {2700: [39, 873, 1952, 2569],      # Mounted Crossbowman -> Cavalry Archer, Elephant Archer,
                   2701: [474, 875, 2571]}           # Xianbei Raider, Bolas Rider, and their upgrades
REPLACEMENTS = dict(Rocketry={**ROCKET_TO_MANGONEL, **SCORPION_TO_CHARIOT}, Shinkichon=ROCKET_TO_MANGONEL,
                    Thunderclap={**ROCKET_TO_MANGONEL, **ROCKET_TO_STONES}, Counterweights=MANGONEL_TO_ROCKET,
                    NorthmensFury=MANGONEL_TO_ROCKET, DoubleCrossbow=SCORPION_TO_CHARIOT,
                    Ballistas=SCORPION_TO_CHARIOT, Hauberk=KNIGHT_TO_HEI_GUANG, Szlachta=KNIGHT_TO_HEI_GUANG,
                    VendelLegacy=KNIGHT_TO_HEI_GUANG, Comitatenses=KNIGHT_TO_HEI_GUANG, Ordonnance=MOUNTED_ARCHERS)

FOOD, GOLD = 0, 3
FOOD_COST, GOLD_COST = 103, 105


def read_tech(b, p):
    req = [r for r in U("<6h", b, p) if r >= 0]; p += 12
    cost = [U("<hhB", b, p + 5 * i) for i in range(3)]; p += 15
    _, civ, _ = U("<3h", b, p); p += 6
    name, desc, effect, _, icon, ext, _ = U("<iihhhii", b, p); p += 22
    if b[p:p + 2] != b"`\n":
        return None
    p += 4 + U("<H", b, p + 2)[0] + 1
    n = U("<h", b, p)[0]; p += 2
    if not 0 <= n < 50:
        return None
    locs = [U("<hhBi", b, p + 9 * i) for i in range(n)]; p += 9 * n
    return p, dict(req=req, civ=civ, cost=[c[:2] for c in cost if c[0] >= 0],
                   name=name, desc=desc, ext=ext, icon=icon, effect=effect, locs=locs)


def read_effect(b, p):
    if b[p:p + 2] != b"`\n":
        return None
    n = U("<H", b, p + 2)[0]; name = b[p + 4:p + 4 + n].decode("latin1"); p += 4 + n
    k = U("<H", b, p)[0]; p += 2
    return p + 11 * k, (name, [U("<Bhhhf", b, p + 11 * j) for j in range(k)])


def read_table(b, starts, count_format, reader):
    for start in starts:
        count = U(count_format, b, start)[0]
        if not 1000 < count < 5000:
            continue
        p, out = start + struct.calcsize(count_format), []
        try:
            while len(out) < count:
                r = reader(b, p)
                if r is None:
                    break
                p, row = r
                out.append(row)
        except struct.error:
            continue
        if len(out) == count:
            return out
    sys.exit("Table not found: the .dat format has changed.")


def unit_header(b, unit):
    """Offset and class. Header: type byte (70), id, name ID, description ID, class."""
    pat, p = struct.pack("<Bh", 70, unit), -1
    while (p := b.find(pat, p + 1)) >= 0:
        name, _, cls = U("<iih", b, p + 3)
        if 4000 < name < 500000 and 0 <= cls < 70:
            return p, cls
    return None


def is_melee(b, unit):
    """Melee units have no projectile. The combat stats follow the unit's armor list:
    terrain, damage resistance, max range, blast radius, reload time, projectile ID, accuracy."""
    start, _ = unit_header(b, unit)
    for q in range(start + 100, start + 4000):
        n = U("<h", b, q)[0]
        if not 2 <= n <= 30:
            continue
        armor = [U("<hh", b, q + 2 + 4 * i) for i in range(n)]
        classes = {c for c, _ in armor}
        # Every unique unit has pierce (3), melee (4) and unique unit (19) armor.
        if not {3, 4, 19} <= classes or not all(0 <= c < 60 and -300 <= a <= 1500 for c, a in armor):
            continue
        _, resist, reach, blast, reload, projectile, accuracy = U("<hffffhh", b, q + 2 + 4 * n)
        if (0 <= resist <= 1 and 0 <= reach <= 12 and 0 <= blast <= 3 and 1.4 < reload < 6
                and -1 <= projectile < 4000 and 0 <= accuracy <= 100):
            assert (projectile < 0) == (reach <= 1), (unit, reach, projectile)
            return projectile < 0
    sys.exit(f"Combat stats of unit {unit} not found")


def main():
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    dat = Path(sys.argv[1]) / "dat"
    b = zlib.decompress((dat / "empires2_x2_p1.dat").read_bytes(), -15)
    t = b.find(b"Mongol Siege Drill")           # tech 6, near the start of the tech table
    e = b.find(b"`\n\x0e\x00Corvinian Army")    # somewhere inside the effect table
    techs = read_table(b, range(t - 6000, t), "<h", read_tech)
    effects = read_table(b, range(e - 400000, e), "<i", read_effect)
    civs = json.loads((dat / "civilizations.json").read_text("utf-8-sig"))["civilization_list"]

    rows, forms, buildings = [], {}, {}
    for civ, c in enumerate(civs):
        if civ == 0 or c.get("era") != "base":
            continue  # Chronicles civs have four castle techs each: not supported
        name = c["internal_name"]
        ids = OVERRIDES.get(civ, (c["unique_tech_id_1"], c["unique_tech_id_2"]))
        slot = {l[2]: i for i in ids for l in techs[i]["locs"] if l[0] == 82}
        assert set(slot) == {CASTLE_BUTTON, IMPERIAL_BUTTON}, (name, ids)
        for i in ids:
            assert techs[i]["civ"] == civ and len(techs[i]["cost"]) == 2, (name, i)
        rows.append((civ, name, slot[CASTLE_BUTTON], slot[IMPERIAL_BUTTON]))
        # Every form of the unique unit, from its elite upgrade (the json has some wrong elite IDs).
        upgrade = effects[techs[c["unique_unit_upgrade_id"]]["effect"]][1]
        pairs = [(x[1], x[2]) for x in upgrade if x[0] == 3]
        pairs.sort(key=lambda p: p[0] != c["unique_unit_id"])
        assert pairs[0][0] == c["unique_unit_id"], name
        # Some upgrades also swap things that aren't trainable units, such as projectiles.
        pairs = [p for p in pairs if unit_header(b, p[0])]
        forms[civ] = [u for p in pairs for u in p]
        # Building for each form the Castle trains; -1 for Krepost, Donjon and similar versions.
        buildings[civ] = []
        for n, (base, _) in enumerate(pairs):
            x = -1
            if n == 0 or base == RATHA_MELEE:
                x = BUILDING_OVERRIDES.get(base) or BUILDING_BY_CLASS[unit_header(b, base)[1]]
            buildings[civ] += [x, x]

    o = ["// GENERATED by tools/generate.py. Edit tools/logic.xs instead.", ""]
    o += [f"const int cSut{k} = {v};" for k, v in TECH.items()]
    empty = next(i for i, (_, cs) in enumerate(effects) if i > 0 and not cs)
    o.append(f"const int cSutEmptyEffect = {empty}; // an effect that does nothing\n")

    def lookup(fn, pairs):
        o.append(f"int {fn}(int civ = -1)\n{{")
        o.extend(f"  if (civ == {k}) {{ return ({v}); }}" for k, v in pairs)
        o.append("  return (-1);\n}\n")

    def lookup2(fn, table):
        o.append(f"int {fn}(int civ = -1, int n = 0)\n{{")
        for k, vs in table.items():
            o.append(f"  if (civ == {k})\n  {{")
            o.extend(f"    if (n == {n}) {{ return ({v}); }}" for n, v in enumerate(vs))
            o.append("    return (-1);\n  }")
        o.append("  return (-1);\n}\n")

    lookup("SutCastleTech", [(r[0], r[2]) for r in rows])
    lookup("SutImperialTech", [(r[0], r[3]) for r in rows])
    o.append("// The civ's unique unit: 0 normal, 1 elite, 2 and up other versions (Donjon, Krepost, melee Ratha)")
    lookup2("SutForm", forms)
    o.append("// 12 barracks, 87 archery range, 101 stable, 49 siege workshop, -1 not trained at the Castle")
    lookup2("SutFormBuilding", buildings)
    melee = {civ: [int(is_melee(b, u)) for u in us] for civ, us in forms.items()}
    o.append("// 1 if that form fights hand to hand, 0 if it has a projectile")
    lookup2("SutFormMelee", melee)
    names = {0: "cSetAttribute", 3: "cUpgradeUnit", 4: "cAddAttribute", 5: "cMulAttribute", 6: "cMulResource"}

    def emit(changes, unit, indent):
        for op, attr, value in changes:
            assert op in (0, 4, 5) and not (op == 0 and attr in (8, 9)), (op, attr)
            o.append(f"{indent}xsEffectAmount({names[op]}, {unit}, {attr}, {value:.6g}, player);")

    def commands(tech):
        return effects[techs[TECH[tech]]["effect"]][1]

    def changes_for(tech, unit):
        return [(x[0], x[3], x[4]) for x in commands(tech) if x[1] == unit]

    all_uus = {u for us in forms.values() for u in us}
    o.append("// Gives unit the stat changes that tech src makes to its original unique unit.\n"
             "// Units the tech already lists are skipped, so nothing applies twice.")
    o.append("void SutCopyUnique(int player = -1, int src = -1, int unit = -1)\n{")
    for k in COPY_UNIQUE:
        base, elite = forms[techs[TECH[k]]["civ"]][:2]
        changes = changes_for(k, base)
        assert changes and changes == changes_for(k, elite), k
        o.append(f"  if (src == cSut{k})\n  {{")
        o.extend(f"    if (unit == {u}) {{ return; }}" for u in sorted({x[1] for x in commands(k)} & all_uus))
        emit(changes, "unit", "    ")
        o.append("  }")
    o.append("}\n")

    o.append("// Gives replacement units the stat changes that tech src makes to the unit they replace.")
    o.append("void SutCopyReplacements(int player = -1, int src = -1)\n{")
    for k, pairs in REPLACEMENTS.items():
        o.append(f"  if (src == cSut{k})\n  {{")
        listed = {x[1] for x in commands(k)}
        for source, targets in pairs.items():
            changes = changes_for(k, source)
            assert changes, (k, source)
            for target in targets:
                assert k in ("Rocketry", "Shinkichon", "Thunderclap") or target not in listed, (k, target)
                emit(changes, target, "    ")
        o.append("  }")
    o.append("}\n")

    # Techs that subtract a fixed amount of gold: a civ discount would push the cost below zero.
    o.append("// Stops gold costs from dropping below zero for civs that already have a discount.")
    o.append("void SutFixCosts(int player = -1, int src = -1, int civ = -1)\n{")
    for k in ("Kamandaran", "ForcedLevy"):
        o.append(f"  if (src == cSut{k})\n  {{")
        for x in commands(k):
            if x[0] == 4 and x[3] == GOLD_COST:
                o.append(f"    xsEffectAmount(cSetAttribute, {x[1]}, cGoldCost, 0, player);")
        o.append("  }")
    o.append("  if (src == cSutHussiteReforms)\n  {")
    shift = {x[1]: -x[4] for x in commands("HussiteReforms") if x[0] == 101 and x[2] == GOLD}
    o.extend(f"    xsEffectAmount(cSetTechCost, {tech}, cAttributeGold, 0, player);" for tech in shift)
    # Civs with cheaper Monastery techs would get the full gold price added as food: give the discount back.
    owner = {t["effect"]: t["civ"] for i, t in enumerate(techs) if t["civ"] > 0 and i not in {k for r in rows for k in r[2:]}}
    tree = {f"{r[1]} Tech Tree": r[0] for r in rows}
    for i, (name, cs) in enumerate(effects):
        civ = owner.get(i, tree.get(name))
        cuts = {x[1]: (x[4] if x[3] == 2 else 0) for x in cs if x[0] in (100, 101) and x[1] in shift and x[2] == GOLD}
        if civ and cuts:
            o.append(f"    if (civ == {civ}) // {name}\n    {{")
            o.extend(f"      xsEffectAmount(cAddTechCost, {t}, cAttributeFood, {-(1 - m) * shift[t]:.6g}, player);"
                     for t, m in cuts.items())
            o.append("    }")
    o.append("  }\n}\n")

    # Hidden follow-up techs: they need a unique tech plus one more tech, by ID, so they stay with the old owner.
    slots = {k: r for r in rows for k in r[2:]}
    follow = [(q, next(r for r in t["req"] if r in slots)) for q, t in enumerate(techs) if set(t["req"]) & set(slots)]
    o.append("// Switches off the hidden follow-ups of a unique tech the player gave away.")
    o.append("void SutClearFollowUps(int player = -1, int slot = -1)\n{")
    for q, k in follow:
        o.append(f"  if (slot == {k}) {{ xsEffectAmount(cModifyTech, {q}, cAttrSetEffect, cSutEmptyEffect, player); }}")
    o.append("}\n")
    # Skip the empty ones and the two that only move a Huskarl or Tarkan button.
    useful = [(q, k) for q, k in follow if effects[techs[q]["effect"]][1] and "[FTT]" not in effects[techs[q]["effect"]][0]]
    o.append(f"const int cSutFollowUps = {len(useful)};\n")
    o.append("// True if follow-up f belongs to tech src and its other required tech is researched.")
    o.append("bool SutFollowUpReady(int player = -1, int src = -1, int f = -1)\n{")
    for f, (q, k) in enumerate(useful):
        done = " || ".join(f"xsGetTechState({r}, player) == cTechStateDone" for r in techs[q]["req"] if r != k)
        o.append(f"  if (f == {f} && src == {k}) {{ return ({done}); }}")
    o.append("  return (false);\n}\n")
    o.append("void SutFollowUpApply(int player = -1, int f = -1)\n{")
    for f, (q, k) in enumerate(useful):
        o.append(f"  if (f == {f}) // {effects[techs[q]['effect']][0]}\n  {{")
        for op, a, b2, c, d in effects[techs[q]["effect"]][1]:
            if op in (3, 6):
                o.append(f"    xsEffectAmount({names[op]}, {a}, {b2}, {d:.6g}, player);")
            elif op == 0 and c == FOOD_COST:  # a fixed price must not undo a bigger discount
                o.append(f"    if (xsGetObjectAttribute(player, {a}, cFoodCost) > {d:.6g}) "
                         f"{{ xsEffectAmount(cSetAttribute, {a}, cFoodCost, {d:.6g}, player); }}")
            else:
                emit([(op, c, d)], a, "    ")
        o.append("  }")
    o.append("}\n")

    before, after = (Path(__file__).parent / "logic.xs").read_text().split("// @@DATA@@")
    o.append(before)
    o.append("// Makes tech slot look and act like tech src, for one player.")
    o.append("void SutCopyTech(int player = -1, int slot = -1, int src = -1)\n{")
    for r in rows:
        for i in r[2:]:
            x = techs[i]; (t1, a1), (t2, a2) = x["cost"]
            o.append(f"  if (src == {i}) // {r[1]}\n  {{\n"
                     f"    SutSetText(player, slot, {x['name']}, {x['desc']}, {x['ext']}, {x['icon']}, {x['effect']});\n"
                     f"    SutSetCost(player, slot, {x['locs'][0][1]}, {t1}, {a1}, {t2}, {a2});\n    return;\n  }}")
    o.append("}\n")
    o.append(after.lstrip())
    out = Path(__file__).parent.parent / "resources/_common/xs/swap_unique_techs.xs"
    out.write_text("\n".join(o))
    labels = {BARRACKS: "barracks", RANGE: "range", STABLE: "stable", WORKSHOP: "workshop"}
    for k, v in labels.items():
        print(f"{v}:", ", ".join(r[1] for r in rows if k in buildings[r[0]]))
    print("melee:", ", ".join(r[1] for r in rows if 1 in melee[r[0]]))
    print("follow-ups:", ", ".join(effects[techs[q]["effect"]][0] for q, _ in useful))
    print(f"{len(rows)} civs written to {out}")


if __name__ == "__main__":
    main()
