# Calculations

Every sum lives in `ondine/naval.py`, `ondine/services.py` or `ondine/fabric.py`, and the tests run them all.

{{T(["Question", "Method", "Where"], [
 ["Water pressure", "1,028 kg/m³ x gravity x depth, with a small allowance for squeezing", "`naval.pressure`"],
 ["Sphere stress", "Thick sphere under outside pressure: 1.5 p b³ / (b³ - a³)", "`naval.sphere_stress`"],
 ["Sphere buckling", "Classic elastic formula x 0.3 for real-world shape errors", "`naval.sphere_buckling`"],
 ["Tube stress and buckling", "Thick tube; long unstiffened tube x 0.5", "`naval.cyl_stress`, `cyl_buckling`"],
 ["Weight and trim", "Add up weight, displaced water and position for every item, then size the foam", "`naval.balance`"],
 ["Flooding", "Balance moments about amidships, including water drag while rising, for every set of releases", "`naval.flooding`"],
 ["Speed and range", "Friction and form drag on the wetted area, with propeller and motor losses", "`naval.range_table`"],
 ["Thruster loss", "Rank of the 6 x 9 force matrix with one thruster removed", "`naval.control_matrix`"],
 ["Docking force", "Seawater pressure on the seal area", "`naval.clamp`"],
 ["Airflow and cooling flow", "Heat over specific heat and temperature rise", "`services.airflow`, `coolant`"],
 ["Pipe and duct size", "Smallest standard size inside Massing's speed and friction limits", "`services.pick`"],
 ["Decks", "Simply supported round sandwich panel", "`fabric.deck`"],
 ["Keel, legs, straps, hoops", "Beam, column and tension formulas", "`fabric.checks`"],
 ["Caissons", "End bearing 9 x clay strength, plus side friction at half strength", "`fabric.caisson`"],
 ["Hull shrinkage", "Thin-shell strain under pressure", "`fabric.moves`"],
 ["Dew point and heat loss", "Magnus formula; flat-wall conduction", "`fabric.warmth`"]])}}

## Main assumptions

{{T(["Assumption", "Value"], [["Titanium Ti-6Al-4V", f"yield {n.YIELD['Ti-6Al-4V']:.0f} MPa, stiffness {n.MODULUS['Ti-6Al-4V']/1e3:.0f} GPa"], ["Steel HY-100", f"yield {n.YIELD['HY-100 steel']:.0f} MPa, stiffness {n.MODULUS['HY-100 steel']/1e3:.0f} GPa"], ["Deep-rated foam", f"{n.FOAM} t/m³"], ["Battery used", "80%"], ["Submarine ship services", f"{n.HOTEL} kW"], ["Seawater at depth", "2 °C"], ["Earthquake", "0.2 g sideways"], ["Clay", "Assumed soft. No survey"]])}}

## What these methods leave out

Openings, welds, joints, dents, fatigue, creep, shape errors measured on a real part, soil variation, and the motion of a flooding boat. Each one could change a size.
