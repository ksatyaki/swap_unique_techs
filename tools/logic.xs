void SutSetText(int player = -1, int slot = -1, int name = -1, int desc = -1, int ext = -1, int icon = -1, int effect = -1)
{
  xsEffectAmount(cModifyTech, slot, cAttrSetName, name, player);
  xsEffectAmount(cModifyTech, slot, cAttrSetDescription, desc, player);
  xsEffectAmount(cModifyTech, slot, cAttrSetExtendedDescription, ext, player);
  xsEffectAmount(cModifyTech, slot, cAttrSetIcon, icon, player);
  xsEffectAmount(cModifyTech, slot, cAttrSetEffect, effect, player);
}

// type: 0 food, 1 wood, 2 stone, 3 gold
void SutSetCost(int player = -1, int slot = -1, int time = -1, int type1 = -1, int amount1 = 0, int type2 = -1, int amount2 = 0)
{
  xsEffectAmount(cModifyTech, slot, cAttrSetTime, time, player);
  xsEffectAmount(cModifyTech, slot, cAttrTypeFirstCost, type1, player);
  xsEffectAmount(cModifyTech, slot, cAttrAmountFirstCost, amount1, player);
  xsEffectAmount(cModifyTech, slot, cAttrTypeSecondCost, type2, player);
  xsEffectAmount(cModifyTech, slot, cAttrAmountSecondCost, amount2, player);
}

// @@DATA@@
// 1 blue, 2 red, 3 green, 4 yellow, 5 aqua, 6 purple, 7 gray, 8 orange
int SutColor(int player = -1)
{
  string tag = xsGetPlayerColorTag(player);
  if (tag == cColorBlue) { return (1); }
  if (tag == cColorRed) { return (2); }
  if (tag == cColorGreen) { return (3); }
  if (tag == cColorYellow) { return (4); }
  if (tag == cColorAqua) { return (5); }
  if (tag == cColorPurple) { return (6); }
  if (tag == cColorGray) { return (7); }
  if (tag == cColorOrange) { return (8); }
  return (9);
}

// Position in color order, starting at 0. Equal colors fall back to player number.
int SutRank(int player = -1)
{
  int rank = 0;
  int mine = SutColor(player);
  for (other = 1; <= xsGetNumPlayers())
  {
    int theirs = SutColor(other);
    if (theirs < mine || (theirs == mine && other < player)) { rank = rank + 1; }
  }
  return (rank);
}

int gSutOpponent = -1; // per player: the opponent they swap with, -1 none

int SutPlayerAtRank(int rank = -1)
{
  for (player = 1; <= xsGetNumPlayers())
  {
    if (SutRank(player) == rank) { return (player); }
  }
  return (-1);
}

// Goes through the players in color order and pairs each one with the next free opponent,
// never an ally. With 1, 3, 5, 7 against 2, 4, 6, 8 that is 1-2, 3-4, 5-6, 7-8.
// A player with no free opponent left keeps their own techs.
void SutPairOpponents()
{
  gSutOpponent = xsArrayCreateInt(9, -1, "SutOpponent");
  int count = xsGetNumPlayers();
  for (first = 0; < count)
  {
    int player = SutPlayerAtRank(first);
    for (second = first + 1; < count)
    {
      int other = SutPlayerAtRank(second);
      if (other > 0 && xsArrayGetInt(gSutOpponent, player) < 0 && xsArrayGetInt(gSutOpponent, other) < 0)
      {
        if (xsGetDiplomacy(player, other) != cDiplomacyAlly)
        {
          xsArraySetInt(gSutOpponent, player, other);
          xsArraySetInt(gSutOpponent, other, player);
        }
      }
    }
  }
}

const int cSutShowRules = 1; // 1 = chat message when a special rule runs, 0 = quiet

int gSutSrc = -1;       // per player and slot: the tech this slot now copies, -1 none
int gSutDone = -1;      // per player and slot: 1 once researched and handled
int gSutFollowUps = -1; // per player and follow-up: 1 once applied

// Castle and Imperial Age slots are stored separately.
int SutIndex(int player = -1, int half = 0)
{
  return (player + half * 10);
}

int SutSlotTech(int civ = -1, int half = 0)
{
  if (half == 0) { return (SutCastleTech(civ)); }
  return (SutImperialTech(civ));
}

rule SutSwap
  active
  minInterval 1
  maxInterval 1
{
  gSutSrc = xsArrayCreateInt(20, -1, "SutSrc");
  gSutDone = xsArrayCreateInt(20, 0, "SutDone");
  gSutFollowUps = xsArrayCreateInt(400, 0, "SutFollowUps");
  SutPairOpponents();
  for (player = 1; <= xsGetNumPlayers())
  {
    int opponent = xsArrayGetInt(gSutOpponent, player);
    if (opponent > 0)
    {
      int mine = xsGetPlayerCivilization(player);
      int theirs = xsGetPlayerCivilization(opponent);
      if (mine != theirs && SutCastleTech(mine) > 0 && SutCastleTech(theirs) > 0)
      {
        for (half = 0; <= 1)
        {
          int slot = SutSlotTech(mine, half);
          int src = SutSlotTech(theirs, half);
          SutCopyTech(player, slot, src);
          SutClearFollowUps(player, slot);
          // These would hand out Huskarls, Tarkans or Serjeants. SutRunRule does the work instead.
          if (src == cSutAnarchy || src == cSutMarauders || src == cSutFirstCrusade)
          {
            xsEffectAmount(cModifyTech, slot, cAttrSetEffect, cSutEmptyEffect, player);
          }
          xsArraySetInt(gSutSrc, SutIndex(player, half), src);
        }
        xsChatData("Player " + player + " now has the unique techs of player %d", opponent);
      }
    }
  }
  xsDisableSelf();
}

void SutGoldToFood(int player = -1, int unit = -1)
{
  float gold = xsGetObjectAttribute(player, unit, cGoldCost);
  float food = xsGetObjectAttribute(player, unit, cFoodCost);
  if (gold <= 0) { return; }
  if (food < 0) { food = 0; }
  xsEffectAmount(cSetAttribute, unit, cGoldCost, 0, player);
  xsEffectAmount(cSetAttribute, unit, cFoodCost, food + gold, player);
}

// Adds a training slot to the unit, then points it at the building. Never reuse an existing
// slot: Konniks and Serjeants need their second one for the Krepost and the Donjon.
void SutAddBuilding(int player = -1, int unit = -1, int building = -1)
{
  if (building < 0) { return; }
  int slots = xsGetObjectAttribute(player, unit, cTrainLocationsTotalNum);
  if (slots < 1) { slots = 1; }
  xsEffectAmount(cSetAttribute, unit, cTrainLocationsTotalNum, slots + 1, player); // copies the last slot
  xsEffectAmount(cSetAttribute, unit, cTrainLocationsEntryMod, slots, player);     // edit the new slot
  xsEffectAmount(cSetAttribute, unit, cTrainLocation, building, player);
  xsEffectAmount(cSetAttribute, unit, cTrainButton, 5, player); // unused in all four buildings
  xsEffectAmount(cSetAttribute, unit, cTrainLocationsEntryMod, 0, player);
}

// Same numbers the game uses when Vendel Legacy gives knights splash damage.
void SutAddSplash(int player = -1, int unit = -1)
{
  if (xsGetObjectAttribute(player, unit, cBlastWidth) <= 0)
  {
    xsEffectAmount(cSetAttribute, unit, cAreaDamage, -5, player);
  }
  xsEffectAmount(cAddAttribute, unit, cBlastWidth, 0.5, player);
}

// Coiled Serpent Array, copied from CoiledSerpentArray in the game's Effects.xs.
void SutSerpentValues()
{
  xsResetTaskAmount();
  xsTaskAmount(cTaskAttrWorkValue1, 0.15);
  xsTaskAmount(cTaskAttrWorkValue2, 30);
  xsTaskAmount(cTaskAttrWorkRange, 15);
  xsTaskAmount(cTaskAttrGatheringSoundInt32, 13406);
  xsTaskAmount(cTaskAttrDepositSoundInt32, 13406);
  xsTaskAmount(cTaskAttrOwnerType, 1);
  xsTaskAmount(cTaskAttrCombatLevelFlag, 3);
  xsTaskAmount(cTaskAttrSearchWaitTime, 0);
}

// unit also counts the player's own unique units as neighbors.
void SutSerpentNearUnique(int player = -1, int civ = -1, int unit = -1)
{
  SutSerpentValues();
  xsTaskAmount(cTaskAttrAutoSearch, 1);
  for (n = 0; < 6)
  {
    int target = SutForm(civ, n);
    if (target > 0) { xsTask(unit, cTaskTypeAura, target, player); }
  }
  xsResetTaskAmount();
}

void SutSerpentUnit(int player = -1, int civ = -1, int unit = -1)
{
  // 96 = has an aura (32) that strengthens itself (64). Skip if the unit already uses those flags.
  if (xsGetObjectAttribute(player, unit, cCombatAbility) < 32)
  {
    xsEffectAmount(cAddAttribute, unit, cCombatAbility, 96, player);
  }
  SutSerpentValues();
  xsTaskAmount(cTaskAttrAutoSearch, 0);
  xsTask(unit, cTaskTypeAura, 93, player);   // Spearman
  xsTaskAmount(cTaskAttrAutoSearch, 1);
  xsTask(unit, cTaskTypeAura, 358, player);  // Pikeman
  xsTask(unit, cTaskTypeAura, 359, player);  // Halberdier
  xsTask(unit, cTaskTypeAura, 1786, player); // the Donjon versions
  xsTask(unit, cTaskTypeAura, 1787, player);
  xsTask(unit, cTaskTypeAura, 1788, player);
  SutSerpentNearUnique(player, civ, unit);
}

// Red Cliffs Tactics, copied from RedCliffs in the game's Effects.xs with the Fire Archer's numbers.
void SutRedCliffsUnit(int player = -1, int unit = -1)
{
  if (xsGetObjectAttribute(player, unit, cCombatAbility) < 128)
  {
    xsEffectAmount(cAddAttribute, unit, cCombatAbility, 128, player);
  }
  xsResetTaskAmount();
  xsTaskAmount(cTaskAttrWorkValue1, -60);
  xsTaskAmount(cTaskAttrWorkValue2, 5);
  xsTaskAmount(cTaskAttrWorkRange, 5);
  xsTaskAmount(cTaskAttrSearchWaitTime, 109);
  xsTaskAmount(cTaskAttrTaskType, cTaskTypeStinger);
  xsTaskAmount(cTaskAttrProceedingGraphic, -1);
  xsTaskAmount(cTaskAttrObjectClass, cFlagClassOffset + cFlagClassBuilding);
  xsModifyObjectTasks(unit, player, 0);
  xsTaskAmount(cTaskAttrProceedingGraphic, 13066);
  xsTaskAmount(cTaskAttrObjectClass, cFlagClassOffset + cFlagClassShip);
  xsModifyObjectTasks(unit, player, 0);
  xsResetTaskAmount();
}

bool SutHasUniqueRule(int src = -1, int civ = -1)
{
  if (src == cSutRedCliffs) { return (SutFormBuilding(civ, 0) == 87); } // archers only: 87 is the archery range
  if (src == cSutLogistica) { return (SutFormMelee(civ, 0) == 1 || SutFormMelee(civ, 2) == 1); } // melee only; 2 is the melee Ratha
  if (src == cSutCorvinian || src == cSutAnarchy || src == cSutMarauders) { return (true); }
  if (src == cSutFirstCrusade || src == cSutCoiledSerpent) { return (true); }
  if (src == cSutRoyalHeirs || src == cSutPaiks || src == cSutComitatenses) { return (true); }
  return (false);
}

// Everything that has to happen on top of the copied tech, once it is researched.
void SutRunRule(int player = -1, int src = -1)
{
  int civ = xsGetPlayerCivilization(player);
  if (SutHasUniqueRule(src, civ) == true)
  {
    for (n = 0; < 6)
    {
      int unit = SutForm(civ, n);
      if (unit > 0)
      {
        if (src == cSutCorvinian) { SutGoldToFood(player, unit); }
        if (src == cSutAnarchy || src == cSutMarauders) { SutAddBuilding(player, unit, SutFormBuilding(civ, n)); }
        if (src == cSutLogistica && SutFormMelee(civ, n) == 1) { SutAddSplash(player, unit); }
        if (src == cSutCoiledSerpent) { SutSerpentUnit(player, civ, unit); }
        if (src == cSutRedCliffs && SutFormBuilding(civ, n) == 87) { SutRedCliffsUnit(player, unit); } // not the melee Ratha
        SutCopyUnique(player, src, unit);
      }
    }
    if (cSutShowRules == 1) { xsChatData("Unique unit rule applied for player %d", player); }
  }
  if (src == cSutFirstCrusade)
  {
    // As the original: 5 units at each of up to 5 Town Centers, plus conversion resistance.
    xsEffectAmount(cModResource, cAttributeSpawnCap, cAttributeSet, 5, player);
    xsEffectAmount(cSpawnUnit, SutForm(civ, 0), 109, 5, player);
    xsEffectAmount(cModResource, cAttributeConvertResistMinAdj, cAttributeAdd, 4, player);
    xsEffectAmount(cModResource, cAttributeConvertResistMaxAdj, cAttributeAdd, 4, player);
  }
  if (src == cSutCoiledSerpent)
  {
    // Spearmen gain HP near the unique units too, as they do near White Feather Guards.
    SutSerpentNearUnique(player, civ, 93);
    SutSerpentNearUnique(player, civ, 358);
    SutSerpentNearUnique(player, civ, 359);
    SutSerpentNearUnique(player, civ, 1786);
    SutSerpentNearUnique(player, civ, 1787);
    SutSerpentNearUnique(player, civ, 1788);
  }
  SutCopyReplacements(player, src);
  SutFixCosts(player, src, civ);
}

rule SutWatch
  active
  minInterval 1
  maxInterval 1
{
  if (gSutFollowUps >= 0)
  {
    for (player = 1; <= xsGetNumPlayers())
    {
      for (half = 0; <= 1)
      {
        int index = SutIndex(player, half);
        int src = xsArrayGetInt(gSutSrc, index);
        if (src > 0)
        {
          if (xsArrayGetInt(gSutDone, index) == 0)
          {
            if (xsGetTechState(SutSlotTech(xsGetPlayerCivilization(player), half), player) == cTechStateDone)
            {
              xsArraySetInt(gSutDone, index, 1);
              SutRunRule(player, src);
            }
          }
          else
          {
            for (f = 0; < cSutFollowUps)
            {
              int key = player * 40 + f;
              if (xsArrayGetInt(gSutFollowUps, key) == 0)
              {
                if (SutFollowUpReady(player, src, f) == true)
                {
                  xsArraySetInt(gSutFollowUps, key, 1);
                  SutFollowUpApply(player, f);
                }
              }
            }
          }
        }
      }
    }
  }
}

void main()
{
}
