# The station

![Station section along the main aisle](../img/B-201.jpg)

## Layout

A hub sphere stands in the middle with six more in a ring around it. Two smaller lock spheres sit at the ends of one straight aisle: the submarine docks at the east end and cargo arrives at the west. The idea comes from cross-dock warehouses, which load on one side and unload on the other.

{{T(["Room", "Use"], [[a.replace("Hub", "Hub "), b] for a, b in rooms("benthos-station")])}}

"A" rooms are on the main deck and "B" rooms on the lower deck.

## Outside

- **Two reactor modules**, far from the crew and on opposite sides
- **Two power yards, A and B**, with switchgear and 20 MWh of batteries each
- **Yard tanks** for oxygen, fresh water and waste
- **Two compute vessels**, 200 kW together, cooled by the sea and swapped whole
- **Three escape pods**, 24 seats for 16 people, so any two hold everyone
- **Cargo lander and crawler**, three survey vehicles in garages, and six listening posts
- **Surface raft** with solar panels and wave converters on a 4,000 m tether

![Main deck plan](../img/B-102.jpg)

## Docking

1. Ondine hovers over the seat, then settles its skirt onto it.
2. Pumps empty the lock. Seawater pressure then clamps the seal with about {{f0(n.clamp()["t"])}} t.
3. Crew check the pressure, open the hatches and climb down.
4. Two contactless pads recharge the batteries in about {{f"{n.charge_hours():.0f}"}} hours.
5. To leave, crew flood the lock again. Nothing else can break that grip, so the flood valve must open without power.

## Building it

{{T(["Step", "Work", "Days offshore"], [[i+1, a, d] for i, (a, d) in enumerate(zip(M.PHASES, (20, 45, 20, 30, 45, 60, 75, 40, 40, 10)))])}}

The days are placeholders that add up to 385. The heaviest module weighs about {{f"{(n.ball(4.2)-n.ball(4))*7.85+40:.0f}"}} t in air but only {{f"{n.module_net():.0f}"}} t under water, so the lift through the surface decides which ship is needed.
