# Ondine and Benthos Station

A concept for a 6,000 m research submarine (Ondine) and the 4,000 m seabed station it docks at (Benthos Station). The models are IFC4, built through [Massing](https://github.com/ibuilder/massing).

**This is a concept, not a design anyone could build from.** Simple formulas set the sizes. Nothing here has had finite-element analysis, model tests, a nuclear review or a classification society.

## What is here

| Path | What it holds |
| --- | --- |
| `docs/` | The website: 3D overview, IFC viewer and PDF drawing viewer. It works offline apart from the web font |
| `docs/ifc/` | Five IFC4 models: submarine, station, both docked, and the services of each on their own |
| `docs/drawings/` | 55 A3 sheets as PDF, singly and as `drawing-set.pdf` |
| `ondine/model.py` | Generates the models |
| `ondine/services.py` | Mechanical, electrical, plumbing, water mist and fire alarm systems, sized from flow |
| `ondine/fabric.py`, `draw_fabric.py` | Keel, frames, deck brackets, linings and floors, with the structural and warmth sums |
| `ondine/naval.py` | Weight, trim, pressure, speed, control and power sums |
| `tests/` | 111 checks on the sums and the models, plus a browser run of every page |

## Turn on the website

1. The repository must be public. GitHub's free plan needs this for Pages.
2. Settings > Pages > Deploy from a branch > `main`, folder `/docs`.

It will appear at `https://ibuilder.github.io/ondine/`.

To see it on your own computer: `python -m http.server -d docs`, then open `http://localhost:8000`.

## Rebuild and test

```sh
git clone https://github.com/ibuilder/massing
pip install -r requirements.txt
export PYTHONPATH=massing/services/data/src
python build.py            # docs/ifc
python tools/export.py     # docs/model.json for the overview page
python proforma.py          # docs/ondine-pro-forma.xlsx and cost.json; needs LibreOffice
python draw.py             # docs/drawings, about nine minutes
python -m pytest tests         # sums and models
python tests/browser.py    # needs Chrome
```

The same source always gives byte-identical IFC files, and a part keeps its GlobalId in every file it appears in.

## What the tests check

- Every pressure vessel has a factor of at least 1.5 on yield and on buckling.
- The submarine floats level and upright, fits its foam, and rises at 15 degrees or less with any one sphere flooded. It still rises if any one release jams.
- It reaches 14 knots, holds across a half-knot current, and keeps control in all six directions with any one thruster lost.
- The station runs on any one power source with 10% to spare, and stays connected if any one sphere is shut.
- Keel, frames, decks, legs and caissons meet their factors, and the keel girders have no breaks.
- Every room has its floor, wall and ceiling finishes, and the lined hull stays above the dew point.
- The IFC files are schema-valid, closed solids, with a material on every part and no unplanned collisions.
- Every service line is joined port to port, from the reactor or battery to the last lamp, tap and mist head. Massing finds nothing left to connect.
- Every duct, pipe and tray passes Massing's speed, friction and NEC tray-fill checks, and no service passes through a hatch.
- The submarine can come straight down onto the dock, and a person can walk every route between spheres.
- The website loads all five models and all 55 sheets, on a desktop and a phone, without errors.

## Known open issues

- Flooding: if one emergency release jams, the boat still rises but at up to 66 degrees. It does so steeper than 30 degrees in 8 of the 49 cases. If an end sphere will not let go, it rises at 41 to 45 degrees.
- Before any release acts, a flooded sphere tips the boat by up to 68 degrees. The speed of flooding and the motion in between are not modeled, and neither is the release hardware.
- A flooded end sphere is let go only once everyone is out and its hatches are shut.
- Holding the boat level after flooding cost weight: about 37 t is left for growth, down from about 80 t.
- Sphere joints, hatches, windows and fatigue have not been analyzed.
- A 6 m titanium sphere with a 180 mm wall is far beyond the crewed spheres built for full ocean depth.
- No seabed reactor of this kind exists. Power, cooling and licensing figures are assumptions.
- Services are a layout, not a detailed design. Drain slopes, pipe supports and insulation, controls, and wiring to thrusters and sonar are not modeled.
- The submarine's hull shortens about 101 mm at full depth. The cradles slide, but the outside pipes and cables are drawn straight and need flexible loops.
- The outer structure weighs about 165 t in air, not the 66 t on the weight sheet. Its foam-cored skin floats, so it weighs less under water than allowed and trim is safe, but the boat is about 1,446 t dry.
- The [pro forma](docs/ondine-pro-forma.xlsx) is a concept estimate: about $8.7 billion to build in the middle case, $3.4 billion to $24.5 billion across the range. Most unit prices are judgment, and no customer or funder has been asked.
- The clay under the station is assumed. No soil survey exists.
- Welds, joints, fatigue, lifting points and docking impact have not been checked.
- Linings leave cold spots at hatches, windows and hull fittings. No finish has been matched to a tested marine product.
- The submarine's emergency battery is not sized, and no fault current or breaker study exists for either vessel.
- Water mist spacing is checked against ordinary sprinkler areas. It needs fire tests of the real rooms.
- Guards and shields need impact tests.

## Protection

Ondine carries no weapons. It relies on depth, speed, quiet, early warning, a smooth skin, guarded propulsors and bow bars. Nothing shocks animals or blasts sound at them.

## Credits

The idea was inspired by the television series seaQuest DSV. The shapes and names here are original, and the project has no link to the series or its owners. MIT license. Bundled libraries keep their own licenses in `docs/vendor/`.
