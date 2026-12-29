# Structure and finishes

## Pressure hulls

| Vessel | Depth, m | Material | Peak stress, MPa | Factor on yield | Factor on buckling |
| --- | --- | --- | --- | --- | --- |
| Ondine sphere | 6,000 | Ti-6Al-4V | 539 | 1.54 | 2.62 |
| Ondine trunk | 6,000 | Ti-6Al-4V | 401 | 2.06 | 1.54 |
| Station sphere | 4,000 | HY-100 steel | 448 | 1.54 | 4.35 |
| Lock sphere | 4,000 | HY-100 steel | 448 | 1.54 | 4.35 |
| Station trunk | 4,000 | HY-100 steel | 334 | 2.07 | 1.88 |
| Lock riser | 4,000 | HY-100 steel | 307 | 2.25 | 2.52 |
| Reactor sphere | 4,000 | HY-100 steel | 448 | 1.54 | 4.35 |
| Compute vessel | 4,000 | HY-100 steel | 350 | 1.97 | 1.60 |
| Escape pod | 4,000 | Ti-6Al-4V | 316 | 2.62 | 5.19 |
| Cargo lander | 4,000 | Ti-6Al-4V | 319 | 2.59 | 5.09 |

The target is 1.5 or better on both.

## Submarine frame

[![Submarine framing](../img/S-101.jpg)](../drawings/S-101.pdf)

- The chain of spheres and trunks is the backbone.
- Two titanium box keels carry the boat on dry blocks and hold the ballast racks.
- Two hoops hold each of spheres 2 to 6. Spheres 1 and 7 hang from their trunks so they can be let go.
- Six straps hold the buoyancy foam down.

**The hull shrinks on every dive.** At full depth each sphere loses about 9 mm of radius, and the chain ends up 101 mm shorter than the keel. Sphere 4 is fixed, the other cradles slide, and decks rest on slip brackets that never clamp the hull.

## Structural checks

| Member | Load case | Factor | Needed |
| --- | --- | --- | --- |
| Keel girder | Dry on blocks 7.4 m apart, whole boat 1,446 t | 2.6 | 1.5 |
| Trunks, spheres as one beam | On the surface in waves, weight x length / 35 | 5.0 | 1.5 |
| Trunk holding an end sphere | Dry, sphere 1 or 7 hung from its trunk | 37.7 | 1.5 |
| Tail longeron | Dry, tail and stern rack unsupported | 6.4 | 1.5 |
| Tail longeron, buckling | Same load, 5.4 m bay | 2.0 | 1.5 |
| Foam strap | Foam pulling up 134 t | 22.6 | 1.5 |
| Sphere hoop | One sphere flooded, 72 t down on two hoops | 33.8 | 1.5 |
| Battery pod pylon | Pod pulling down 30 t, 1.1 m out | 71.8 | 1.5 |
| Submarine deck panel | 5 kPa over the whole deck | 12.5 | 1.5 |
| Station main deck panel | 5 kPa over the whole deck | 9.5 | 1.5 |
| Station lower deck panel | 10 kPa over the whole deck | 12.2 | 1.5 |
| Raking leg | 0.2 g sideways, legs bent | 3.2 | 1.3 |
| Raking leg, sphere flooded | Weight of 280 t of water added | 30.7 | 1.5 |

## Station foundations

| Suction caisson | Load on one, kN | Holds, kN | Factor | Needed |
| --- | --- | --- | --- | --- |
| Sphere caisson, normal | 154 | 1,529 | 9.9 | 2.0 |
| Sphere caisson, sphere flooded | 1,071 | 1,529 | 1.4 | 1.3 |
| Sphere caisson, 0.2 g earthquake | 752 | 1,529 | 2.0 | 1.3 |
| Reactor caisson, normal | 608 | 1,692 | 2.8 | 2.0 |

Sphere caissons are 3 m across and 10 m deep. The clay strength is assumed: 2.0 kPa at the seabed, gaining 1.5 kPa a meter. No survey exists.

## Finishes

[![Interior sections](../img/A-301.jpg)](../drawings/A-301.pdf)

| Code | Finish |
| --- | --- |
| F1 | Studded rubber sheet, 8 mm |
| F2 | Seamless resin, coved at the edge, 8 mm |
| F3 | Ribbed anti-slip aluminum plate, 8 mm |
| F4 | Wool carpet tile on rubber, 8 mm |
| W1 | Perforated aluminum, sound absorbing |
| W2 | Stainless steel 316L, sealed joints |
| W3 | Wool fabric on acoustic board |
| W4 | Plain painted aluminum |
| C1 | Perforated aluminum, white |
| C2 | Plain washable aluminum, white |
| I1 | Foil-faced polyimide foam, no panel |

| Room | Finishes |
| --- | --- |
| S1 | F1 W1 C1 |
| S2 | F4 W1 C1 |
| S3 | F2 W2 C2 |
| S4 | F3 W2 C2 |
| S5 | F2 W2 C2 |
| S6 | F4 W3 C1 |
| S7 | F2 W4 C2 |
| Hub A | F4 W1 C1 |
| Hub B | F3 W4 |
| R1A | F1 W1 C1 |
| R1B | F3 W4 |
| R2A | F2 W2 C2 |
| R2B | F2 W2 |
| R3A | F2 W2 C2 |
| R3B | F3 W4 |
| R4A | F3 W4 C2 |
| R4B | F3 W4 |
| R5A | F4 W3 C1 |
| R5B | F2 W3 |
| R6A | F1 W1 C1 |
| R6B | F2 W2 |
| D1 | F3 W2 C2 |
| D2 | F3 W2 C2 |

Linings are 45 mm thick: a 2 mm panel on foil-faced foam. They keep the wall face near 19 °C, above the 10 °C dew point, so walls stay dry. Bare hull would lose about 15 kW a sphere; lined, it loses 1.3 kW. Every panel comes off so the hull behind it can be inspected.

---

[Back: Power and services](04-power-and-services.md) | [Contents](README.md) | [Next: Safety](06-safety.md)
