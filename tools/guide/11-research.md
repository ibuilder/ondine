# Research behind the design

## What each source changed

{{T(["Looked at", "What the design took from it"], [
 ["Losharik, a Russian deep submarine", "Titanium spheres in a chain. The machinery sits in the aft sphere"],
 ["China's cold-seep seabed lab", "Batteries outside the crew spheres, and escape capsules on top"],
 ["USS Thresher", "No seawater pipe in a crewed sphere. Emergency rise uses dropped weight, not blown tanks"],
 ["NR-1", "Bottoming wheels, viewports, arms and tunnel thrusters"],
 ["Naval submarine air systems", "Two complete air plants in each vessel"],
 ["Tier III data centers", "Two separate routes for power and cooling, each serviceable while running"],
 ["Project Natick", "Sealed, unattended compute vessels cooled by the sea"],
 ["Cross-dock tilt-up warehouses", "One straight aisle, docks at both ends, repeated modules, lifts planned first"],
 ["The 1967 swordfish strike on Alvin", "Smooth sealed skin, bow bars, window shields"],
 ["The 2005 AS-28 net entanglement", "Guards, a shaft cutter, a folding mast"]])}}

## Power sources considered

{{T(["Source", "Result"], [["Heat-pipe fission reactor", "Used. The only steady source big enough besides a cable"], ["Shore cable", "Used as backup"], ["Reactor waste heat", "Used for fresh water and warmth"], ["Thermoelectric bypass", "Used for life safety. No moving parts"], ["Radioisotope unit", "Used in a very small role, about 0.1 kW each"], ["Solar and wave", "Used on a surface raft, about 60 kW together"], ["Hydrothermal vent turbine", "Could give about 945 kW, but only beside a vent"], ["Heat of the plain seabed", "Too weak: about 0.5 kW from a whole hectare"], ["Fusion", "Not ready"]])}}

## Sources

{{"\n".join(f"- [{a}]({u})" for a, u in SITE)}}

## Cost sources

{{"\n".join(f"- [{COSTSRC[k]}]({u})" for k, u in P.S.items())}}
