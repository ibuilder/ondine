# Code and rebuilding

## What each file does

| File | Job |
| --- | --- |
| `ondine/naval.py` | Pressure, weight, trim, flooding, speed, power sums |
| `ondine/model.py` | Draws both vessels as IFC |
| `ondine/services.py` | Sizes and routes air, water, power, cooling, mist and alarms |
| `ondine/fabric.py` | Keel, frames, foundations, decks and finishes, with their sums |
| `build.py` | Writes the five IFC files |
| `draw.py`, `draw_fabric.py` | Cut the drawings from the models |
| `proforma.py` | Writes the spreadsheet and `cost.json` |
| `tools/export.py` | Writes `docs/model.json` for the 3D page |
| `tools/guide.py` | Fills in this guide from `tools/guide/` with current numbers |
| `tests/` | Checks on the sums, models, costs, guide and web pages |

## Rebuild everything

```sh
git clone https://github.com/ibuilder/ondine && cd ondine
git clone https://github.com/ibuilder/massing
pip install -r requirements.txt
export PYTHONPATH=massing/services/data/src
python build.py                 # IFC files, about a minute
python tools/export.py          # 3D page data
python proforma.py              # spreadsheet; needs LibreOffice
python draw.py                  # drawings, about nine minutes
python tools/guide.py           # this guide
python -m pytest tests          # sums, models, costs, guide
python tests/browser.py         # every page; needs Chrome
```

The same source always gives byte-identical IFC files.

## Common changes

| To change | Edit | Then |
| --- | --- | --- |
| Depth, sphere size or wall | `SUB` or `STA` in `model.py`, and `VESSELS` in `naval.py` | Rebuild everything |
| A weight or its position | `items()` in `naval.py` | Run the tests; trim and flooding will tell you |
| A room's finishes | `ROOM` in `fabric.py` | `build.py`, `draw.py` |
| A price | `B`, `R` or `I` in `proforma.py` | `proforma.py`, `tools/guide.py` |
| Words in this guide | `tools/guide/`, not `docs/guide/` | `tools/guide.py` |

## What the tests check

- Strength, buckling, trim, stability, speed and power
- Every flooded sphere, and every flooded sphere with one release jammed
- Valid IFC, closed solids, a material on every part, no unplanned collisions
- Every service joined end to end, with none passing through a hatch
- A person can walk every route, and the submarine can descend onto its dock
- Keel girders with no breaks, and finishes in every room
- The spreadsheet adds up and matches the web page
- This guide matches the code
- Every page loads on a desktop and a phone

GitHub runs all of it on each push.

## Massing problems found along the way

- The web viewer does not draw revolved solids, so round parts here are meshes.
- Revolved shapes in `family_shapes.py` come out flat.
- `fourd_ifc.py` leaves required fields blank.

These are worked around here and not yet fixed in Massing.

---

[Back: Research behind the design](11-research.md) | [Contents](README.md)
