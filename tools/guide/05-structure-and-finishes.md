# Structure and finishes

## Pressure hulls

{{T(["Vessel", "Depth, m", "Material", "Peak stress, MPa", "Factor on yield", "Factor on buckling"], [[v["name"], f0(v["depth"]), v["mat"], f"{v['stress']:.0f}", f"{v['sf']:.2f}", f"{v['buckling_sf']:.2f}"] for v in n.vessel_checks()])}}

The target is 1.5 or better on both.

## Submarine frame

![Submarine framing](../img/S-101.jpg)

- The chain of spheres and trunks is the backbone.
- Two titanium box keels carry the boat on dry blocks and hold the ballast racks.
- Two hoops hold each of spheres 2 to 6. Spheres 1 and 7 hang from their trunks so they can be let go.
- Six straps hold the buoyancy foam down.

**The hull shrinks on every dive.** At full depth each sphere loses about {{f"{fb.moves()['radius_mm']:.0f}"}} mm of radius, and the chain ends up {{f"{fb.moves()['whole_mm']:.0f}"}} mm shorter than the keel. Sphere 4 is fixed, the other cradles slide, and decks rest on slip brackets that never clamp the hull.

## Structural checks

{{T(["Member", "Load case", "Factor", "Needed"], [[c["name"], c["case"], f"{c['sf']:.1f}", c["need"]] for c in fb.checks()])}}

## Station foundations

{{T(["Suction caisson", "Load on one, kN", "Holds, kN", "Factor", "Needed"], [[c["name"], f0(c["load"]), f0(c["cap"]), f"{c['cap']/c['load']:.1f}", c["need"]] for c in fb.footings()])}}

Sphere caissons are {{f"{fb.CAN['d']:.0f} m across and {fb.CAN['L']:.0f} m deep"}}. The clay strength is assumed: {{fb.CLAY["su0"]}} kPa at the seabed, gaining {{fb.CLAY["k"]}} kPa a meter. No survey exists.

## Finishes

![Interior sections](../img/A-301.jpg)

{{T(["Code", "Finish"], [[k, v[0]] for k, v in fb.FIN.items()])}}

{{T(["Room", "Finishes"], [[a.replace("Hub", "Hub "), b] for a, b in fb.ROOM.items()])}}

Linings are 45 mm thick: a 2 mm panel on foil-faced foam. They keep the wall face near {{f"{fb.warmth(2.8)['face']:.0f}"}} °C, above the {{f"{fb.warmth(2.8)['dew']:.0f}"}} °C dew point, so walls stay dry. Bare hull would lose about {{f"{fb.warmth(2.8)['bare_kw']:.0f}"}} kW a sphere; lined, it loses {{f"{fb.warmth(2.8)['loss_kw']:.1f}"}} kW. Every panel comes off so the hull behind it can be inspected.
