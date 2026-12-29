# What is built, what is a draft, and what is missing

Ondine is a concept. "Built and tested" means the file exists and automatic checks pass. It does not mean the design is safe to build.

## Built and tested

{{T(["Item", "What exists", "What is checked"], [
 ["Submarine model", f"{f0(parts['ondine-submarine'])} parts in {len(rooms('ondine-submarine'))} rooms", "Valid IFC, closed solids, materials, no unplanned collisions"],
 ["Station model", f"{f0(parts['benthos-station'])} parts in {len(rooms('benthos-station'))} rooms", "The same, plus walkable routes and a clear path down to the dock"],
 ["Services", "Air, cooling, oxygen, water, waste, power, lighting, mist and alarms", "Every line joined end to end; speed, friction and tray fill"],
 ["Drawings", f"{len(index)} A3 sheets", "Every sheet opens; plans are cut from the models"],
 ["Pressure hulls", f"{len(n.vessel_checks())} vessel types", "At least 1.5 on yield and on buckling, by formula"],
 ["Weight and trim", f"{len(n.balance()['items'])} weight items", "Floats level and upright"],
 ["Flooding", "Release plan for each of seven spheres", f"Rises at {n.flooding()['worst']:.0f} degrees or less; still rises with any one release jammed"],
 ["Structure", f"{len(fb.checks())} member checks and {len(fb.footings())} caisson cases", "Meets the factor listed for each"],
 ["Finishes", "Floor, wall and ceiling for 23 rooms", "Every room covered; walls stay above the dew point"],
 ["Cost workbook", "Three cases, five phases, live formulas", "Adds up and matches the website"],
 ["Website and guide", "3D view, IFC viewer, drawings, costs, guide", "Every page loads on a desktop and a phone; guide numbers match the code"]])}}

## Draft: real numbers, weak footing

- **Prices.** Weights come from the models, but most unit prices are judgment.
- **Reactors.** Output, heat and weight are assumptions. No seabed reactor like this exists.
- **Soil.** The clay strength is assumed, and no site is chosen.
- **Schedule.** Every duration is a placeholder.
- **Outer structure weight.** The frame and skin weigh about 165 t in air, not the 66 t on the weight sheet. Trim is safe, but the sheet needs updating.
- **Growth margin.** About 37 t is left, which is thin.
- **Mist spacing.** Checked against ordinary sprinkler areas. It needs fire tests.
- **Service checks.** They use rules for buildings on land.

## Missing

**Engineering analysis**

- Computer stress analysis of sphere joints, hatches, windows and welds
- Fatigue from repeated dives
- The speed of flooding and the motion before weights release
- Release hardware
- Docking impact, lifting and vibration
- Fault currents and circuit breakers
- Size of the submarine's emergency battery
- Impact tests of guards and shields

**Drawings and models**

- Escape routes and safety signs
- Schedule of every opening through the hulls
- Controls and alarm wiring
- Wiring to thrusters, arms, lights and sonar
- Lifting and dry-docking plan
- Corrosion protection plan
- Flexible loops for outside pipes and cables, since the hull shortens {{f"{fb.moves()['whole_mm']:.0f}"}} mm at depth
- Pipe supports, insulation and drain slopes

**The project itself**

- A site, a soil survey and environmental permits
- A classification society, a nuclear regulator and a legal owner
- Funding, partners and customers

## The three hardest problems

1. **The titanium spheres.** They are far larger than the crewed spheres built for this depth. Making and testing one is phase 1 of the plan.
2. **The reactor.** Without it the station depends on a long shore cable.
3. **Flooding.** The plan works on paper only if the crew get out and the releases work.
