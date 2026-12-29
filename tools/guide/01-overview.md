# Overview

Ondine is a concept for a crewed research submarine that works at {{f0(SUB.depth)}} m. Benthos Station is the seabed base it docks at, {{f0(STA.depth)}} m down, for power, air, water, supplies and crew changes.

![Section and deck plan of Ondine](../img/O-101.jpg)

## The two vessels

{{T(["", "Ondine, the submarine", "Benthos Station"], [
 ["Working depth", f"{f0(SUB.depth)} m", f"{f0(STA.depth)} m"],
 ["Water pressure there", f"{n.pressure(6000):.0f} MPa", f"{n.pressure(4000):.0f} MPa"],
 ["People", "12", "16"],
 ["Pressure hulls", "Seven titanium spheres, 5.6 m inside, 180 mm wall", "Seven steel spheres, 8 m inside, 200 mm wall, and two lock spheres, 6 m inside"],
 ["Size", f"{LOA:.1f} m overall", "Six spheres in a ring around a hub, 15 m center to center"],
 ["Weight in air", f"about {f0(fb.dry())} t", f"heaviest single lift about {(n.ball(4.2)-n.ball(4))*7.85+40:.0f} t"],
 ["Power", "20 MWh of batteries", "Two 1,000 kW reactors, a 1,000 kW shore cable, 40 MWh of batteries"],
 ["Top speed", f"{n.top_speed():.1f} knots", "Fixed to the seabed"],
 ["Parts in the IFC model", f0(parts["ondine-submarine"]), f0(parts["benthos-station"])]])}}

## Why it looks the way it does

- **Spheres carry the pressure.** A sphere resists outside pressure with the least metal. The smooth outer shape is a thin skin with seawater on both sides.
- **Heat leaves through closed loops.** No seawater pipe enters a crewed sphere, so a broken pipe cannot flood one.
- **Every sphere can stand alone.** Shut its hatches and it still has air, light, a fire system and four days of emergency oxygen.
- **Everything important comes twice.** Power, cooling and air each have an A side and a B side that take different routes.
- **The submarine stays light and the station stays heavy.** Ondine must float itself. Benthos Station is thick steel on purpose, so it stays put.

## Where the idea came from

The starting point was the research submarine in the television series seaQuest DSV. That ship was about 307 m long with 212 people aboard. Ondine is a new, much smaller design with its own shape and name, and no link to the series or its owners.

## What this is not

This is a concept. Simple formulas set the sizes. It has had no finite-element analysis, scale-model test, nuclear review, soil survey or class approval, and nobody should build from it. [What is built and what is missing](../../CAPABILITIES.md) lists the gaps.
