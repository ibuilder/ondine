"""Fill in the guide: python tools/guide.py. Reads tools/guide/*.md, writes docs/guide/*.md, docs/guide.html, README.md and CAPABILITIES.md. {{...}} is Python, so numbers always match the code."""
import collections, glob, json, os, re, sys
sys.path.insert(0, os.getcwd())
import ifcopenshell, ifcopenshell.geom, markdown
from types import SimpleNamespace as NS
from ondine import naval as n, fabric as fb, services as sv, model as M
import proforma as P
f0 = lambda x: f"{x:,.0f}"; usd = lambda x: f"${x/1e3:.1f} billion" if x >= 999.5 else f"${x:,.0f} million" if x >= 9.95 else f"${x:.1f} million"
def T(h, rows): return "\n".join(["| " + " | ".join(h) + " |", "|" + " --- |"*len(h)] + ["| " + " | ".join(str(c) for c in r) + " |" for r in rows])
_ifc = {}
def ifc(k): return _ifc.setdefault(k, ifcopenshell.open(f"docs/ifc/{k}.ifc"))
NAMES = ("ondine-submarine", "benthos-station", "station-with-submarine-docked", "ondine-systems", "benthos-systems")
def rooms(k): return [(s.LongName, s.Name) for s in ifc(k).by_type("IfcSpace")]
def classes(k):
    a, b = (collections.Counter(e.is_a() for e in ifc(q).by_type("IfcElement")) for q in NAMES[:2]); return [[f"`{c}`", f0(a[c]), f0(b[c])] for c, _ in (a + b).most_common(k)]
SHEETS = {"G-001": "Cover picture and list of sheets", "O-101": "Lengthwise section and deck plan with main dimensions", "O-102": "Side, top and bottom views", "O-103": "Cuts at the lock and thrusters, and bow and stern views", "O-104": "Every weight, the trim result and the hull factors", "O-105": "Thrusters, guards, speed, range and answers to outside risks", "O-106": "What drops and how the boat rises for each flooded sphere",
 "B-101": "Whole site: station, yards, reactors, cable and garages", "B-102": "Main deck rooms, trunks and locks", "B-103": "Lower deck rooms", "B-201": "Section west to east through both locks", "B-202": "Section with the submarine docked", "M-101": "Station power sources, buses and loads", "M-102": "How cooling, cabin air and fresh water flow", "C-101": "Ten build steps with placeholder durations",
 "M-201": "Ducts, air handlers and grilles", "M-202": "Cooling pipes, oxygen lines and valves", "E-201": "Boards, trays, lights and outlets", "P-201": "Cold and hot water, drains and tanks", "F-201": "Mist heads, cylinders, sensors and alarms", "M-301": "Ducts, air handlers and grilles", "M-302": "Ducts and transfer fans", "M-303": "Cooling pipes, oxygen lines and valves", "M-304": "Cooling pipes and oxygen lines", "E-301": "Boards, trays, lights and outlets", "E-302": "Cable routes and equipment feeds", "P-301": "Cold and hot water, drains", "P-302": "Tanks, pumps, toilets and showers", "F-301": "Mist heads, cylinders, sensors and alarms", "F-302": "Mist heads, sensors and alarms",
 "M-203": "How services stack up inside two submarine spheres", "M-311": "How services stack up inside two station spheres", "M-312": "Ring mains, yard lines and coolers outside", "S-001": "Loads, materials, soil, hull shrinkage and weight takeoff", "S-002": "Every member and caisson with its factor", "S-101": "Keels, longerons, hoops, straps and racks from the side and below", "S-102": "Six cuts through the frame", "S-103": "Seven decks with openings and slip brackets", "S-201": "Caissons, legs and braces in plan", "S-202": "Legs and caissons in elevation, with clay strength by depth", "S-203": "Main decks with openings and slip brackets", "S-204": "Lower decks with openings and slip brackets",
 "A-101": "Floors and wall linings by room", "A-201": "Floors and wall linings by room", "A-202": "Floors, wall linings and privacy curtains", "A-102": "Ceilings with lights, air, mist and sensors", "A-203": "Ceilings with lights, air, mist and sensors", "A-301": "Three cut-through rooms, and the heat and dew point sums", "A-401": "Finishes and areas for all 23 rooms", "A-402": "Every hatch and window with size and count", "E-101": "Submarine batteries, buses, loads and running times", "E-102": "Supply against demand when each source fails", "M-401": "Equipment and devices, counted", "M-402": "Lengths by size and system", "M-403": "Service sums and Massing's own check results"}
COSTSRC = dict(cold="China cold-seep facility cost", lab600="China cold-seep lab weight", va="Virginia-class cost, Congressional Research Service", vat="Virginia-class displacement, Congressional Research Service", alvin="Alvin 2013 rebuild cost", alvinw="Alvin weight", triton="Triton 36000/2 Limiting Factor", inl="Microreactor cost estimates, Idaho National Laboratory", ooi="Ocean Observatories Initiative build cost", ooiy="Ocean Observatories Initiative yearly budget", arf="US academic fleet funding", csv="Subsea ship day rates", cable="Telecom cable cost", power="Power cable cost", proteus="Proteus seabed lab", day="Research ship day rates")
GUIDE = {"01": "The two vessels, and why they look this way", "02": "Rooms, weight, speed and thrusters", "03": "Rooms, outside equipment, docking and build order", "04": "Power, air, cooling, water and fire systems", "05": "Hull strength, frames, foundations, floors and linings", "06": "Flooding, escape, fire, animals and boats", "07": "The five files, coordinates and data on each part", "08": "Every sheet and what it shows", "09": "Cost, income, phases and the spreadsheet", "10": "Formulas, assumptions and what they leave out", "11": "What the research changed, with every source", "12": "Files, rebuild steps, tests and common changes"}
def length():
    """Overall length of the submarine, measured from its solids."""
    g = ifcopenshell.geom.settings(); g.set("use-world-coords", True); it = ifcopenshell.geom.iterator(g, ifc(NAMES[0]), os.cpu_count() or 2); it.initialize(); lo, hi = 9e9, -9e9
    while True:
        v = it.get().geometry.verts[::3]
        if v: lo, hi = min(lo, *v), max(hi, *v)
        if not it.next(): return hi - lo
def make():
    page = open("docs/index.html").read(); site = re.findall(r"\['([^']+)','(https?://[^']+)'\]", re.search(r"const S=\[(.*?)\];", page, re.S)[1])
    ns = dict(n=n, fb=fb, sv=sv, M=M, P=P, T=T, f0=f0, usd=usd, os=os, rooms=rooms, classes=classes, SUB=NS(**M.SUB), STA=NS(**M.STA), parts={k: len(ifc(k).by_type("IfcElement")) for k in NAMES}, D=json.load(open("docs/cost.json")), index=json.load(open("docs/drawings/index.json")), SHEETS=SHEETS, COSTSRC=COSTSRC, SITE=site, GUIDE=GUIDE, LOA=length())
    out = {}; src = sorted(glob.glob("tools/guide/*.md")); ttl = [open(p).read().split("\n")[0][2:] for p in src]; base = [os.path.basename(p) for p in src]
    ns.update(TTL=ttl, BASE=base); fill = lambda p: re.sub(r"\{\{(.*?)\}\}", lambda m: str(eval("(" + m[1].strip() + ")", ns)), open(p).read(), flags=re.S).rstrip()
    for q in ("README.md", "CAPABILITIES.md"): out[q] = fill(f"tools/guide/top/{q}") + "\n"
    for i, p in enumerate(src):
        t = fill(p)
        nav = " | ".join(([f"[Back: {ttl[i-1]}]({base[i-1]})"] if i else []) + ["[Contents](README.md)"] + ([f"[Next: {ttl[i+1]}]({base[i+1]})"] if i + 1 < len(src) else [])); out[f"docs/guide/{base[i]}"] = f"{t}\n\n---\n\n{nav}\n"
    link = lambda t, d: re.sub(r"!\[([^]]+)\]\((\S*img/([A-Z]-\d+)\.jpg)\)", rf"[![\1](\2)]({d}drawings/\3.pdf)", t)      # sheet pictures open the full PDF
    out = {p: link(t, "../" if p.startswith("docs/guide/") else "docs/") for p, t in out.items()}
    out["docs/guide/README.md"] = "# Guide to Ondine and Benthos Station\n\n" + "\n".join(f"{i+1}. [{a}]({b})" for i, (a, b) in enumerate(zip(ttl, base))) + "\n\nThis guide is also [one web page](https://ibuilder.github.io/ondine/guide.html). Its numbers are filled in from the code, so edit `tools/guide/` and run `python tools/guide.py`.\n"
    head = re.sub(r"<title>.*?</title>", "<title>Ondine guide</title>", open("docs/cost.html").read().split("<nav>")[0]); head = re.sub(r'(<meta name="description" content=")[^"]*', r"\1How the submarine and station work, what was checked, and what is missing.", head); nv = re.search(r"<nav>.*?</nav>", open("docs/cost.html").read(), re.S)[0].replace(" aria-current=page", "").replace('href="guide.html"', 'href="guide.html" aria-current=page'); B = []
    for t_, b in zip(ttl, base):
        h = markdown.markdown(out[f"docs/guide/{b}"].rsplit("\n---\n", 1)[0], extensions=["tables", "fenced_code"]); k = b[:-3]; h = h.replace("<h1>", f'<h2 id="{k}" class="ch">', 1).replace("</h1>", "</h2>", 1)
        h = re.sub(r"<h2>(.*?)</h2>", r"<h3>\1</h3>", h); h = h.replace('src="../', 'src="').replace('href="../../CAPABILITIES.md"', 'href="https://github.com/ibuilder/ondine/blob/main/CAPABILITIES.md"').replace('href="../', 'href="').replace("<table>", '<div class="tw" tabindex="0"><table>').replace("</table>", "</table></div>").replace("<img ", '<img loading="lazy" '); B.append(f"<section>{h}</section>")
    css = """<style>
header.top{padding:18px 16px;background:var(--deep)}.wrap{display:grid;grid-template-columns:260px minmax(0,1fr);gap:40px;max-width:1240px;margin:0 auto;padding:24px 16px 80px}.toc{position:sticky;top:12px;align-self:start;max-height:calc(100vh - 24px);overflow:auto}.toc a{display:flex;align-items:center;min-height:44px;text-decoration:none;border-bottom:1px solid var(--line)}
main section{padding-bottom:44px;margin-bottom:32px;border-bottom:1px solid var(--line)}main h2{margin-bottom:16px;scroll-margin-top:12px}main h3{margin:30px 0 10px}main ul,main ol{max-width:70ch;padding-left:22px}main li{margin-bottom:7px}main img{display:block;width:100%;height:auto;background:#fff;border-radius:6px;margin:16px 0}
.tw{overflow-x:auto;margin:14px 0 18px}table{border-collapse:collapse;min-width:min(100%,460px)}td,th{text-align:left;vertical-align:top;padding:8px 22px 8px 0;border-bottom:1px solid var(--line);font-variant-numeric:tabular-nums}pre{overflow:auto;background:var(--deep);padding:14px;border-radius:6px}code{font-size:.92em;overflow-wrap:anywhere}pre code{overflow-wrap:normal}
@media(max-width:820px){.wrap{display:block}.toc{position:static;max-height:none;margin-bottom:28px}}
</style>"""
    out["docs/guide.html"] = head + nv + css + '<header class="top"><h1>Guide</h1></header><div class="wrap"><div class="toc" role="navigation" aria-label="Chapters">' + "".join(f'<a href="#{b[:-3]}">{a}</a>' for a, b in zip(ttl, base)) + "</div><main>" + "\n".join(B) + "</main></div></body></html>\n"
    return out
if __name__ == "__main__":
    os.makedirs("docs/guide", exist_ok=True)
    for p, t in make().items(): open(p, "w").write(t)
    print("guide written")
