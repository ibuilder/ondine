# Safety

## If a sphere floods

One submarine sphere holds about {{f"{n.flooding()['flood']:.0f}"}} t of water. The boat can drop weight until it rises at {{f"{n.flooding()['worst']:.0f}"}} degrees or less.

![What drops in each flooding case](../img/O-106.jpg)

{{T(["Sphere that floods", "Tilt before anything drops", "What is let go", "Tilt while rising", "Lift, t"], [[f"S{i+1}", f"{abs(n.flooding()['before'][i]):.0f}°", ", ".join((["the sphere itself"] if p["release"] else []) + list(p["drop"])), f"{abs(p['deg']):.0f}°", f"{p['lift']:.0f}"] for i, p in enumerate(n.flooding()["plans"])])}}

**What could still go wrong**

- **A release jams:** the boat still rises, but at up to {{f"{n.flooding()['jam_worst']:.0f}"}} degrees. It passes 30 degrees in 8 of 49 cases.
- **An end sphere will not let go:** it rises at {{" to ".join(f"{abs(x):.0f}" for x in n.flooding()["stuck_sphere"])}} degrees.
- **The first moments:** the flooding speed and the motion before release are not modeled.
- **People:** an end sphere goes only after everyone is out, its hatches are shut and two people agree. Anyone still inside would be lost with it.

## Getting out

- **Submarine:** the boat itself is the lifeboat. It drops weight and rises. Sphere 4 is the refuge.
- **Station:** three pods on top hold eight people each. They float up by themselves.
- **Station layout:** if any one sphere is shut off, the others stay connected.

## Fire and bad air

- Low-smoke wool, rubber, resin and metal finishes
- Water mist in every sphere, with its own stored water
- Sensors for smoke, oxygen, carbon dioxide, carbon monoxide and hydrogen
- Four days of emergency air behind any shut hatch

## Animals, boats and nets

Ondine carries no weapons, and nothing on it shocks animals or blasts sound at them.

{{T(["Risk", "Answer"], [["Fish or whale strike", f"45 mm titanium bow bars, each able to absorb {n.guard_bar():.1f} kJ. A swordfish like the one that hit Alvin in 1967 carries about {n.swordfish():.1f} kJ at 10 m/s"], ["Animals near blades", "Guards on every duct and tunnel"], ["Nets and ropes", "Smooth skin, folding mast, cutter on the shaft"], ["Boats and drones", "Hear them early, go deeper, leave quietly"], ["Tampering at the station", "Depth, six listening posts, two separate cable routes"]])}}

## Biggest unknowns

1. Nobody has made a crewed titanium sphere this large for this depth.
2. No crewed seabed station has run on a reactor.
3. The release gear exists only as a list of parts and weights.
