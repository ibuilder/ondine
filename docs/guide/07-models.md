# IFC models

All five files are IFC4. Open them on the [models page](https://ibuilder.github.io/ondine/models.html), in [Massing](https://github.com/ibuilder/massing), or in any IFC program.

| File | What it holds | Parts | Size |
| --- | --- | --- | --- |
| [`ondine-submarine.ifc`](../ifc/ondine-submarine.ifc) | The submarine, complete | 1,792 | 6.9 MB |
| [`benthos-station.ifc`](../ifc/benthos-station.ifc) | The station, complete | 4,227 | 15.4 MB |
| [`station-with-submarine-docked.ifc`](../ifc/station-with-submarine-docked.ifc) | Both, with the submarine on Dock 1 | 6,019 | 22.6 MB |
| [`ondine-systems.ifc`](../ifc/ondine-systems.ifc) | Submarine services only | 1,432 | 3.6 MB |
| [`benthos-systems.ifc`](../ifc/benthos-systems.ifc) | Station services only | 3,647 | 10.1 MB |

## How they are organized

- **Submarine:** one level. Center of the boat is 0, bow is +x, port is +y, up is +z.
- **Station:** seabed at 0, lower deck +8.00 m, main deck +10.15 m, docking level +16.50 m. North is +y.
- **Rooms:** 7 in the submarine and 16 in the station, as `IfcSpace`.
- **Names:** parts inside a sphere start with its code, such as `S3 air handler`.
- **IDs:** a part keeps the same GlobalId in every file it appears in, and in every rebuild.

## Data on each part

Every part has a material and a property set called `Massing_Subsea`:

| Property | Meaning |
| --- | --- |
| Group | Color and filter group, such as `pressure`, `keel` or `chw` |
| Phase | Build step, 0 to 9 |
| System | Service it belongs to, such as `Supply air` or `Power A` |
| Airflow_CFM, Cooling_kW, Watts | Sizes on equipment |
| Finish, FinishName, Area_m2, Mass_kg | On floors, linings and ceilings |

## Most common parts

| Type | Submarine | Station |
| --- | --- | --- |
| `IfcPipeSegment` | 275 | 895 |
| `IfcCableSegment` | 285 | 627 |
| `IfcPipeFitting` | 146 | 647 |
| `IfcCableFitting` | 164 | 382 |
| `IfcMember` | 214 | 312 |
| `IfcCableCarrierSegment` | 70 | 203 |
| `IfcDuctSegment` | 104 | 161 |
| `IfcCableCarrierFitting` | 70 | 189 |
| `IfcDuctFitting` | 69 | 98 |
| `IfcValve` | 36 | 66 |
| `IfcAirTerminal` | 35 | 63 |
| `IfcTank` | 31 | 64 |
| `IfcCovering` | 35 | 53 |
| `IfcLightFixture` | 29 | 47 |
| `IfcOutlet` | 28 | 42 |
| `IfcFireSuppressionTerminal` | 21 | 39 |

## Known quirks

- Round shapes are triangle meshes, because the web viewer does not draw revolved solids.
- Welds, bolts, cable glands and pipe supports are not modeled.

---

[Back: Safety](06-safety.md) | [Contents](README.md) | [Next: Drawings](08-drawings.md)
