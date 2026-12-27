# For coding agents

Read `docs/DETAILS.md` first. It has the rules, the decisions already made, how the script works and what needs testing.

- **Ask the owner before adding or changing a rule.** Don't guess which units a tech should affect.
- Edit `tools/logic.xs` and `tools/generate.py`. Never edit `resources/_common/xs/swap_unique_techs.xs`, which is generated.
- Rebuild with `python3 tools/generate.py "<AoE2DE>/resources/_common"`.
- XS can't be run outside the game. Say clearly what is untested, and update the checklist in `docs/DETAILS.md`.
- When a rule changes, update `README.md` and `docs/DETAILS.md` too.
- Don't commit converted community maps.
