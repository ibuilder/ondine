# The submarine

## Layout, bow to stern

{{T(["Sphere", "Use", "What it is for"], [[f"S{i+1}", a, b] for i, (a, b) in enumerate(M.SUB_ROOMS)])}}

The spheres sit in a line, 7.4 m apart, joined by short titanium trunks 1.2 m across inside. Each trunk has a hatch at both ends. Sphere 4 also has a trunk down through the belly, where the submarine locks onto the station.

![Cross-sections and end views](../img/O-103.jpg)

## Outside the spheres

- **Skin:** smooth, foam-cored glass and carbon composite, 60 mm thick. It carries no pressure.
- **Foam:** about {{f"{n.balance()['foam_need']:.0f}"}} m³ of syntactic foam above and beside the spheres holds the boat up. There is room for {{f"{n.balance()['foam_room']:.0f}"}} m³.
- **Battery pods:** one each side, filled with oil so sea pressure cannot crush them.
- **Work gear:** two arms and a sample basket at the bow, two garages for remote vehicles, wheels for resting on the bottom, and bow and side sonar.
- **Windows:** five cone-shaped acrylic viewports in sphere 1, each behind a clear shield.

## Weight and balance

A submarine at depth must weigh exactly what the water it pushes aside weighs. These are the items on the weight sheet. "Floats by" is the weight of water each item displaces.

{{T(["Item", "Weight, t", "Floats by, t", "Distance ahead of center, m", "Height, m"], [[i[0], f"{i[1]:.1f}", f"{i[2]:.1f}", f"{i[3]:.1f}", f"{i[4]:.1f}"] for i in n.balance()["items"]] + [["**Total**", f"**{n.balance()['mass']:.0f}**", f"**{n.balance()['disp']:.0f}**", "", ""]])}}

- **Trim:** under 0.1 degree, so it floats level.
- **Stability:** the center of buoyancy is {{f"{n.balance()['BG']*100:.0f}"}} cm above the center of gravity, so it stays upright.
- **Growth:** {{f"{next(i[1] for i in n.balance()['items'] if 'margin' in i[0]):.0f}"}} t is held back for weight growth. That is thin for a real project.
- **Dry weight:** a takeoff of the outer structure puts the boat at about {{f0(fb.dry())}} t in air. The sheet allows only 66 t for those parts. They float well enough that underwater balance still works.

## Moving and holding still

{{T(["Speed", "Power", "Time on one charge", "Range"], [[f"{r['kn']} knots", f"{f0(r['kw'])} kW", f"{f0(r['h'])} hours", f"{f0(r['km'])} km"] for r in n.range_table()])}}

These use 80% of the 20 MWh battery and include 70 kW to run the ship.

{{T(["Thruster", "Push, kN", "Direction"], [[t[0].capitalize(), t[3], "Ahead and astern" if t[2][0] else "Sideways" if t[2][1] else "Up and down"] for t in n.THRUSTERS])}}

With any one thruster lost, the other eight still control all six directions. The boat reaches {{f"{n.sprint()['to_kn']:.0f}"}} knots from rest in about {{f"{n.sprint()['seconds']:.0f}"}} seconds and can hold station across a {{f"{n.hover()['side_current_kn']:.1f}"}} knot current.
