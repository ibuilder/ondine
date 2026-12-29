# Ondine and Benthos Station

[![check](https://github.com/ibuilder/ondine/actions/workflows/check.yml/badge.svg)](https://github.com/ibuilder/ondine/actions/workflows/check.yml)

A concept for a crewed research submarine that works at 6,000 m, and the seabed station that resupplies it at 4,000 m. It includes full IFC models, 55 drawings, tested engineering sums and a cost workbook, all generated from code through [Massing](https://github.com/ibuilder/massing).

**[See it live](https://ibuilder.github.io/ondine/)**: 3D model, [IFC viewer](https://ibuilder.github.io/ondine/models.html), [drawings](https://ibuilder.github.io/ondine/drawings.html), [costs](https://ibuilder.github.io/ondine/cost.html), [guide](https://ibuilder.github.io/ondine/guide.html)

![Ondine approaching Benthos Station](docs/img/cover.jpg)

**Not for construction.** Simple formulas set the sizes. No engineer, naval architect, nuclear regulator or classification society has reviewed any of it. See [what is built and what is missing](CAPABILITIES.md).

## At a glance

|  | Ondine | Benthos Station |
| --- | --- | --- |
| What it is | Battery-powered research submarine | Permanent seabed lab and dock |
| Depth | 6,000 m | 4,000 m |
| People | 12 | 16 |
| Pressure hull | Seven titanium spheres in a line | Seven steel spheres in a ring, plus two locks |
| Size | 67.6 m long | Spheres 8 m across inside, ring 30 m across |
| Power | 20 MWh of batteries | Two reactors and a shore cable, 1,000 kW each, and 40 MWh of batteries |
| Speed and range | 14.7 knots; 871 km at 3 knots | Fixed in place |
| Model | 1,792 parts, 7 rooms | 4,227 parts, 16 rooms |

Building both would cost about $8.7 billion in the middle case, with a range of $3.4 billion to $24.5 billion. Most prices are judgment.

## Inside the submarine

![Cutaway of the seven spheres](docs/img/submarine-cutaway.jpg)

| Sphere | Room | Notes |
| --- | --- | --- |
| S1 | Observation and piloting | Bow sphere, five acrylic viewports |
| S2 | Command and sonar | Navigation, sonar, vehicle control |
| S3 | Wet lab and life support A | Sample transfer; first scrubber and oxygen set |
| S4 | Docking lock and refuge | Belly hatch; bus tie; emergency battery |
| S5 | Galley and mess | 12 seats in two sittings |
| S6 | Berthing | 12 bunks |
| S7 | Machinery and life support B | Unattended when closed up; second scrubber and oxygen set |

## The station

![Benthos Station](docs/img/station.jpg)

The submarine docks at one end of a straight aisle and cargo lands at the other. Labs, cabins, the mess and the medical bay sit around the ring. The reactors, batteries, tanks and compute vessels stay outside. If any one sphere is shut, the others stay connected.

## Guide

| Page | What it covers |
| --- | --- |
| [Overview](docs/guide/01-overview.md) | The two vessels, and why they look this way |
| [The submarine](docs/guide/02-submarine.md) | Rooms, weight, speed and thrusters |
| [The station](docs/guide/03-station.md) | Rooms, outside equipment, docking and build order |
| [Power and services](docs/guide/04-power-and-services.md) | Power, air, cooling, water and fire systems |
| [Structure and finishes](docs/guide/05-structure-and-finishes.md) | Hull strength, frames, foundations, floors and linings |
| [Safety](docs/guide/06-safety.md) | Flooding, escape, fire, animals and boats |
| [IFC models](docs/guide/07-models.md) | The five files, coordinates and data on each part |
| [Drawings](docs/guide/08-drawings.md) | Every sheet and what it shows |
| [Cost and plan](docs/guide/09-cost-and-plan.md) | Cost, income, phases and the spreadsheet |
| [Calculations](docs/guide/10-calculations.md) | Formulas, assumptions and what they leave out |
| [Research behind the design](docs/guide/11-research.md) | What the research changed, with every source |
| [Code and rebuilding](docs/guide/12-code.md) | Files, rebuild steps, tests and common changes |

## Drawings

| Set | Sheets |
| --- | --- |
| Cover | [G-001](docs/drawings/G-001.pdf) |
| Submarine | [O-101](docs/drawings/O-101.pdf), [O-102](docs/drawings/O-102.pdf), [O-103](docs/drawings/O-103.pdf), [O-104](docs/drawings/O-104.pdf), [O-105](docs/drawings/O-105.pdf), [O-106](docs/drawings/O-106.pdf) |
| Station | [B-101](docs/drawings/B-101.pdf), [B-102](docs/drawings/B-102.pdf), [B-103](docs/drawings/B-103.pdf), [B-201](docs/drawings/B-201.pdf), [B-202](docs/drawings/B-202.pdf) |
| Structure | [S-001](docs/drawings/S-001.pdf), [S-002](docs/drawings/S-002.pdf), [S-101](docs/drawings/S-101.pdf), [S-102](docs/drawings/S-102.pdf), [S-103](docs/drawings/S-103.pdf), [S-201](docs/drawings/S-201.pdf), [S-202](docs/drawings/S-202.pdf), [S-203](docs/drawings/S-203.pdf), [S-204](docs/drawings/S-204.pdf) |
| Finishes | [A-101](docs/drawings/A-101.pdf), [A-201](docs/drawings/A-201.pdf), [A-202](docs/drawings/A-202.pdf), [A-102](docs/drawings/A-102.pdf), [A-203](docs/drawings/A-203.pdf), [A-301](docs/drawings/A-301.pdf), [A-401](docs/drawings/A-401.pdf), [A-402](docs/drawings/A-402.pdf) |
| Mechanical | [M-101](docs/drawings/M-101.pdf), [M-102](docs/drawings/M-102.pdf), [M-201](docs/drawings/M-201.pdf), [M-202](docs/drawings/M-202.pdf), [M-301](docs/drawings/M-301.pdf), [M-302](docs/drawings/M-302.pdf), [M-303](docs/drawings/M-303.pdf), [M-304](docs/drawings/M-304.pdf), [M-203](docs/drawings/M-203.pdf), [M-311](docs/drawings/M-311.pdf), [M-312](docs/drawings/M-312.pdf), [M-401](docs/drawings/M-401.pdf), [M-402](docs/drawings/M-402.pdf), [M-403](docs/drawings/M-403.pdf) |
| Electrical | [E-201](docs/drawings/E-201.pdf), [E-301](docs/drawings/E-301.pdf), [E-302](docs/drawings/E-302.pdf), [E-101](docs/drawings/E-101.pdf), [E-102](docs/drawings/E-102.pdf) |
| Plumbing | [P-201](docs/drawings/P-201.pdf), [P-301](docs/drawings/P-301.pdf), [P-302](docs/drawings/P-302.pdf) |
| Fire | [F-201](docs/drawings/F-201.pdf), [F-301](docs/drawings/F-301.pdf), [F-302](docs/drawings/F-302.pdf) |
| Construction | [C-101](docs/drawings/C-101.pdf) |

[Download the full set](docs/drawings/drawing-set.pdf) or read [what each sheet shows](docs/guide/08-drawings.md).

[![Submarine section and deck plan](docs/img/O-101.jpg)](docs/drawings/O-101.pdf)

## What is in the repository

| Path | What it holds |
| --- | --- |
| [`docs/ifc/`](docs/ifc) | Five IFC4 models |
| [`docs/drawings/`](docs/drawings) | 55 A3 sheets, singly and as one PDF |
| [`docs/ondine-pro-forma.xlsx`](docs/ondine-pro-forma.xlsx) | Live cost workbook |
| [`docs/guide/`](docs/guide/README.md) | The guide listed above |
| `docs/*.html` | The website |
| [`ondine/`](ondine) | Sums, geometry, services, structure and finishes |
| `build.py`, `draw.py`, `proforma.py` | Write the models, drawings and workbook |
| [`tools/`](tools) | Website export and guide text |
| [`tests/`](tests) | Checks run on every push |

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

- Any flooded submarine sphere can be answered by dropping weight. The boat then rises at 15 degrees or less, or up to 66 degrees if one release jams.
- Ondine carries no weapons. It relies on depth, quiet, early warning, a smooth skin, guarded thrusters and bow bars. Nothing shocks animals or blasts sound at them.

[Read the safety chapter](docs/guide/06-safety.md).

## More

[What is built and missing](CAPABILITIES.md) | [How to contribute](CONTRIBUTING.md) | [Changes](CHANGELOG.md) | [Research and sources](docs/guide/11-research.md)

## Credits

The idea was inspired by the television series seaQuest DSV. The shapes and names here are original, and the project has no link to the series or its owners. MIT license. Bundled libraries keep their own licenses in `docs/vendor/`.
