#!/usr/bin/env python3
"""Make a "Swapped" version of any community map you have installed.

Usage: python3 tools/wrap_map.py "<path to map>.rms" "HyperRandom"
Writes resources/_common/random-map-scripts/Swapped <name>.rms
Community maps belong to their authors: ask before publishing a converted copy.
"""
import re, sys
from pathlib import Path

if len(sys.argv) != 3:
    sys.exit(__doc__)
src, name = Path(sys.argv[1]), sys.argv[2]
text = src.read_bytes()
if re.search(rb"^\s*#includeXS", text, re.M):
    sys.exit("This map already loads its own XS script. The two would need merging by hand.")
folder = Path(__file__).resolve().parent.parent / "resources/_common/random-map-scripts"
out = folder / f"Swapped {name}.rms"
out.write_bytes(b"#includeXS swap_unique_techs.xs\r\n" + text)
print("Wrote", out)
