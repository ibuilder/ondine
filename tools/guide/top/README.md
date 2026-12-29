# Ondine and Benthos Station

[![check](https://github.com/ibuilder/ondine/actions/workflows/check.yml/badge.svg)](https://github.com/ibuilder/ondine/actions/workflows/check.yml)

A concept for a crewed research submarine that works at 6,000 m, and the seabed station that resupplies it at 4,000 m. It includes full IFC models, {{len(index)}} drawings, tested engineering sums and a cost workbook, all generated from code through [Massing](https://github.com/ibuilder/massing).

**[See it live](https://ibuilder.github.io/ondine/)**: 3D model, [IFC viewer](https://ibuilder.github.io/ondine/models.html), [drawings](https://ibuilder.github.io/ondine/drawings.html), [costs](https://ibuilder.github.io/ondine/cost.html), [guide](https://ibuilder.github.io/ondine/guide.html)

![Ondine approaching Benthos Station](docs/img/cover.jpg)

**Not for construction.** Simple formulas set the sizes. No engineer, naval architect, nuclear regulator or classification society has reviewed any of it. See [what is built and what is missing](CAPABILITIES.md).

## At a glance

{{T(["", "Ondine", "Benthos Station"], [
 ["What it is", "Battery-powered research submarine", "Permanent seabed lab and dock"],
 ["Depth", "6,000 m", "4,000 m"], ["People", "12", "16"],
 ["Pressure hull", "Seven titanium spheres in a line", "Seven steel spheres in a ring, plus two locks"],
 ["Size", f"{LOA:.1f} m long", "Spheres 8 m across inside, ring 30 m across"],
 ["Power", "20 MWh of batteries", "Two reactors and a shore cable, 1,000 kW each, and 40 MWh of batteries"],
 ["Speed and range", f"{n.top_speed():.1f} knots; {f0(n.range_table()[0]['km'])} km at 3 knots", "Fixed in place"],
 ["Model", f"{f0(parts['ondine-submarine'])} parts, {len(rooms('ondine-submarine'))} rooms", f"{f0(parts['benthos-station'])} parts, {len(rooms('benthos-station'))} rooms"]])}}

Building both would cost about {{usd(D["total"][1])}} in the middle case, with a range of {{usd(D["total"][0])}} to {{usd(D["total"][2])}}. Most prices are judgment.

## Inside the submarine

![Cutaway of the seven spheres](docs/img/submarine-cutaway.jpg)

{{T(["Sphere", "Room", "Notes"], [[f"S{i+1}", a, b] for i, (a, b) in enumerate(M.SUB_ROOMS)])}}

## The station

![Benthos Station](docs/img/station.jpg)

The submarine docks at one end of a straight aisle and cargo lands at the other. Labs, cabins, the mess and the medical bay sit around the ring. The reactors, batteries, tanks and compute vessels stay outside. If any one sphere is shut, the others stay connected.

## Guide

{{T(["Page", "What it covers"], [[f"[{t}](docs/guide/{b})", GUIDE[b[:2]]] for t, b in zip(TTL, BASE)])}}

## Drawings

{{T(["Set", "Sheets"], [[a, ", ".join(f"[{s['no']}](docs/drawings/{s['no']}.pdf)" for s in index if s["no"][0] in k)] for a, k in (("Cover", "G"), ("Submarine", "O"), ("Station", "B"), ("Structure", "S"), ("Finishes", "A"), ("Mechanical", "M"), ("Electrical", "E"), ("Plumbing", "P"), ("Fire", "F"), ("Construction", "C"))])}}

[Download the full set](docs/drawings/drawing-set.pdf) or read [what each sheet shows](docs/guide/08-drawings.md).

![Submarine section and deck plan](docs/img/O-101.jpg)

## What is in the repository

{{T(["Path", "What it holds"], [["[`docs/ifc/`](docs/ifc)", "Five IFC4 models"], ["[`docs/drawings/`](docs/drawings)", f"{len(index)} A3 sheets, singly and as one PDF"], ["[`docs/ondine-pro-forma.xlsx`](docs/ondine-pro-forma.xlsx)", "Live cost workbook"], ["[`docs/guide/`](docs/guide/README.md)", "The guide listed above"], ["`docs/*.html`", "The website"], ["[`ondine/`](ondine)", "Sums, geometry, services, structure and finishes"], ["`build.py`, `draw.py`, `proforma.py`", "Write the models, drawings and workbook"], ["[`tools/`](tools)", "Website export and guide text"], ["[`tests/`](tests)", "Checks run on every push"]])}}

## Rebuild and test

```sh
git clone https://github.com/ibuilder/ondine && cd ondine
git clone https://github.com/ibuilder/massing
pip install -r requirements.txt
export PYTHONPATH=massing/services/data/src
python build.py && python tools/export.py    # models and 3D page
python proforma.py                           # workbook; needs LibreOffice
python draw.py                               # drawings, about nine minutes
python tools/guide.py                        # this page and the guide
python -m pytest tests && python tests/browser.py
```

To view the website on your own computer, run `python -m http.server -d docs` and open `http://localhost:8000`.

## Safety and protection

- Any flooded submarine sphere can be answered by dropping weight. The boat then rises at {{f"{n.flooding()['worst']:.0f}"}} degrees or less, or up to {{f"{n.flooding()['jam_worst']:.0f}"}} degrees if one release jams.
- Ondine carries no weapons. It relies on depth, quiet, early warning, a smooth skin, guarded thrusters and bow bars. Nothing shocks animals or blasts sound at them.

[Read the safety chapter](docs/guide/06-safety.md).

## More

[What is built and missing](CAPABILITIES.md) | [How to contribute](CONTRIBUTING.md) | [Changes](CHANGELOG.md) | [Research and sources](docs/guide/11-research.md)

## Credits

The idea was inspired by the television series seaQuest DSV. The shapes and names here are original, and the project has no link to the series or its owners. MIT license. Bundled libraries keep their own licenses in `docs/vendor/`.
