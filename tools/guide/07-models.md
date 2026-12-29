# IFC models

All five files are IFC4. Open them on the [models page](https://ibuilder.github.io/ondine/models.html), in [Massing](https://github.com/ibuilder/massing), or in any IFC program.

{{T(["File", "What it holds", "Parts", "Size"], [[f"[`{k}.ifc`](../ifc/{k}.ifc)", d, f0(parts[k]), f"{os.path.getsize(f'docs/ifc/{k}.ifc')/1e6:.1f} MB"] for k, d in (("ondine-submarine", "The submarine, complete"), ("benthos-station", "The station, complete"), ("station-with-submarine-docked", "Both, with the submarine on Dock 1"), ("ondine-systems", "Submarine services only"), ("benthos-systems", "Station services only"))])}}

## How they are organized

- **Submarine:** one level. Center of the boat is 0, bow is +x, port is +y, up is +z.
- **Station:** seabed at 0, lower deck +8.00 m, main deck +10.15 m, docking level +16.50 m. North is +y.
- **Rooms:** {{len(rooms("ondine-submarine"))}} in the submarine and {{len(rooms("benthos-station"))}} in the station, as `IfcSpace`.
- **Names:** parts inside a sphere start with its code, such as `S3 air handler`.
- **IDs:** a part keeps the same GlobalId in every file it appears in, and in every rebuild.

## Data on each part

Every part has a material and a property set called `Massing_Subsea`:

{{T(["Property", "Meaning"], [["Group", "Color and filter group, such as `pressure`, `keel` or `chw`"], ["Phase", "Build step, 0 to 9"], ["System", "Service it belongs to, such as `Supply air` or `Power A`"], ["Airflow_CFM, Cooling_kW, Watts", "Sizes on equipment"], ["Finish, FinishName, Area_m2, Mass_kg", "On floors, linings and ceilings"]])}}

## Most common parts

{{T(["Type", "Submarine", "Station"], classes(16))}}

## Known quirks

- Round shapes are triangle meshes, because the web viewer does not draw revolved solids.
- Welds, bolts, cable glands and pipe supports are not modeled.
