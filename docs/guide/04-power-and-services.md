# Power and services

## Station power

[![Station one-line power diagram](../img/M-101.jpg)](../drawings/M-101.pdf)

| Source | Output, kW | Side | Notes |
| --- | --- | --- | --- |
| Reactor A | 1000 | A | Heat pipes, no coolant pumps, one turbine |
| Reactor B | 1000 | B | Same |
| Shore cable | 1000 | B | 10 kV DC, kept as backup |
| Surface raft | 60 | A | Solar and wave |
| Thermoelectric bypass | 60 | A and B | No moving parts; needs its reactor's core warm |
| Batteries | 40 MWh | A and B | 20 MWh each side |

| Load | kW |
| --- | --- |
| Ship services: air, water, heat, light | 300 |
| Compute vessels | 200 |
| Charging the submarine | 500 |
| Life safety, part of ship services | 60 |

- Either reactor or the cable can run the station alone if charging drops to 300 kW.
- With every source gone, the batteries run life safety for 22 days.
- Sides A and B share no trench, yard or ring main, and have no tie between them.

## Submarine power

[![Submarine one-line power diagram](../img/E-101.jpg)](../drawings/E-101.pdf)

Port batteries feed side A and starboard batteries feed side B at 1 kV DC. Every sphere has a board on each side, and either can run it. The only link is a normally open tie in sphere 4. On batteries alone, sitting still, the ship runs for 9.5 days.

## Air

- Two air plants on each vessel, in different spheres. Either one carries everyone.
- Each plant filters, dries, removes carbon dioxide, burns off carbon monoxide and hydrogen, and adds oxygen.
- Every sphere has its own air handler, 141 to 527 CFM.
- With hatches shut, each sphere has four days of oxygen candles and carbon dioxide absorbent.

## Cooling and heat

Fresh water carries heat to finned coolers outside. The sea around them is about 2 °C, and warm water rises off the fins by itself, so no seawater pump is needed. The station has four coolers and needs three.

## Water, waste and fire

- **Fresh water:** the station makes it from seawater with waste heat. The submarine carries about 2,884 L, enough for 11 days.
- **Waste:** held in tanks and sent up with the cargo lander or offloaded at the dock.
- **Fire:** water mist in every sphere, fed from its own cylinders, plus smoke and gas sensors, alarms and a panel. The mist runs without power.

## How the networks are modeled

Every duct, pipe, tray and cable is a real IFC connection, port to port. Massing can trace a lamp back to a battery. Pipe and duct sizes come from the flow. Massing's checks find no open ends and no failures on speed, friction or tray fill. Those rules are for buildings on land, so they catch mistakes but do not approve a submarine.

---

[Back: The station](03-station.md) | [Contents](README.md) | [Next: Structure and finishes](05-structure-and-finishes.md)
