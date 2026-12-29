"""Structural, finishes and extra power sheets. Runs inside draw.py, which passes in its sheet class, models and helpers."""
import collections, math, re
import numpy as np, ifcopenshell.util.element as ue
from ondine import fabric as fb, naval as n, services as sv, model
FILL_FAB = {k: "#" + v for k, v in fb.COLOR.items()}
def sheets(E):
    Sheet, sub, sta, N1, N2, S, FILL, SUBX, STAC, INSIDE, box, arrow, f0 = (E[k] for k in "Sheet sub sta N1 N2 S FILL SUBX STAC INSIDE box arrow f0".split()); lines = lambda s, x, y, L, dy=5.6, size=2.9: [s.t(x, y+i*dy, l, size) for i, l in enumerate(L)]
    P_ = lambda m, g: ue.get_psets(m.f.by_guid(g))["Massing_Subsea"]
    def disc(s, net, c, cx, cy, k, z, rad, tags, own=None, title="", edge=.12, fill=None):
        """Cut at height z of the chosen parts of one sphere."""
        for t_ in tags:
            for g, cl, me in net.m.bake:
                if net.m.g[g] != t_ or np.hypot(*(me.bounds.mean(0)[:2]-c[:2])) > rad or (own and not re.match(rf"({own}) ", net.m.nm[g]) and t_ in fb.TAGS + ("bearing",)): continue
                R_ = [[(cx+(v[0]-c[0])*k, cy-(v[1]-c[1])*k) for v in q if np.hypot(*(np.array(v)-c[:2])) < rad+.5] for q in net.cuts(g, me, z)]; R_ = [q for q in R_ if len(q) > 2]
                if R_: s.path(R_, (fill or {}).get(t_, FILL.get(t_, "#c7d0d2")), edge)
        if title: s.t(cx, cy + rad*k + 5, title, 2.9, 700, "middle")
    def swatch(s, x, y, tags, step=6):
        for i, (t_, l) in enumerate(tags): s.rect(x, y+i*step-3, 6, 3.6, FILL.get(t_, t_), "#16262c", .15); s.t(x+8.5, y+i*step, l, 2.8)
    SHELL = ("pressure", "collar"); PALE = {"pressure": "#d5dcde", "collar": "#e2e7e8", "fitout": "#efeae0", "plant": "#e4ece6", "hatch": "#f0dfae", "deck": "#e9edec"}; out = []
    mv, wt, wS, it = fb.moves(), fb.outer(), fb.warmth(2.8), fb.interior()

    # ---------- structure ----------
    s = Sheet("S-001", "Structural basis: loads, soil, movement and weight")
    s.table(20, 26, ["Load or allowance", "Value used"], [("Submarine dry weight, with a takeoff of the outer structure", f"{fb.dry():,.0f} t"), ("Deck load, submarine and station main decks", "5 kPa (104 psf)"), ("Deck load, station lower decks", "10 kPa (209 psf), for plant and stores"), ("Earthquake at the seabed", "0.2 g sideways, with half the displaced water moving too"), ("Waves with the submarine on the surface", "Bending of weight x length / 35"), ("Flooded sphere", f"{n.flooding()['flood']:.0f} t in the submarine, {n.ball(4)*n.rho_sea(4000):.0f} t in the station"), ("Factor on yield", "1.5; 1.3 in an earthquake"), ("Factor on soil", "2.0 normal; 1.3 flooded or earthquake")], [88, 88], 2.8, 5.6)
    s.table(214, 26, ["Material", "Yield", "Where"], [("Titanium Ti-6Al-4V", "828 MPa", "Submarine spheres, keel, frames, hoops"), ("Steel HY-100", "690 MPa", "Station pressure hulls"), ("Steel S355", "355 MPa", "Station legs, braces, caissons, decks"), ("Aluminum 6082-T6", "240 MPa", "Submarine decks"), ("Stainless 316L with PTFE", "Slip face", "Deck brackets")], [50, 26, 96], 2.8, 5.6)
    s.table(214, 70, ["Clay under the station", "Value"], [("Strength at the seabed", f"{fb.CLAY['su0']:.0f} kPa"), ("Gain with depth", f"{fb.CLAY['k']:.1f} kPa a meter"), ("Basis", "Assumed soft abyssal clay. No survey exists")], [56, 116], 2.8, 5.6)
    s.t(20, 92, "The hull shrinks on every dive", 3.6, 700); lines(s, 20, 99, [f"At 6,000 m each submarine sphere loses {mv['radius_mm']:.0f} mm of radius, and the chain of seven ends up {mv['whole_mm']:.0f} mm shorter than the keel beside it.", "So sphere 4 is fixed and every other cradle slides. Decks never touch the hull: they rest on slip brackets with a 60 mm gap all round.", f"Station spheres lose {mv['station_mm']:.0f} mm of radius once, on the way down, before they are joined."])
    s.table(20, 122, ["Cradle", "S1", "S2", "S3", "S4", "S5", "S6", "S7"], [["Slides at full depth, mm"] + [f"{v:.0f}" if v else "fixed" for v in mv["slide_mm"]]], [46] + [16]*7, 2.8, 5.6); s.t(20, 138, "S1 and S7 have no cradle. They hang from their trunks so they can be let go.", 2.8)
    s.t(20, 152, "Weight taken off the model", 3.6, 700); y = s.table(20, 160, ["Outer structure", "Metal and foam", "Weight in air"], [(a, f"{v:.1f} m3", f"{v*r:.0f} t") for a, v, r, _ in fb.OUTER] + [("Total", "", f"{wt['mass']:.0f} t")], [74, 34, 30], 2.8, 5.4)
    lines(s, 20, y+3, [f"The weight sheet (O-104) allows 66 t in air, {wt['allowed']:.0f} t under water, for these parts. The takeoff is {wt['mass']:.0f} t in air,", f"but the foam-cored skin floats, so under water it lifts {-wt['net']:.0f} t. Trim is safe. The dry weight for docking and lifting is higher."])
    s.table(214, 160, ["Inside the submarine's spheres", "Weight"], [(a, f"{v:.1f} t") for a, v in it] + [("Allowance", f"{n.OUTFIT:.0f} t")], [90, 30], 2.8, 5.4); out.append(s)
    s = Sheet("S-002", "Structural checks"); C = fb.checks(); s.table(20, 26, ["Member", "Load case", "Demand", "Limit", "Factor", "Needed"], [(c["name"], c["case"], f"{c['stress']:,.0f} {c.get('unit', 'MPa')}", f"{c['limit']:,.0f}", f"{c['sf']:.1f}", f"{c['need']:.1f}") for c in C], [66, 104, 34, 24, 20, 20], 2.9, 6)
    s.table(306, 26, ["Deck panel", "Sag", "Limit"], [(a, f"{fb.deck(q)['sag_mm']:.0f} mm", f"{fb.deck(q)['limit_mm']:.0f} mm") for a, q in (("Submarine", "sub"), ("Station main", "main"), ("Station lower", "lower"))], [40, 24, 22], 2.9, 6)
    s.table(20, 124, ["Suction caisson", "Load on one", "Holds", "Factor", "Needed", "First size, 2.2 m x 4 m"], [(c["name"], f"{c['load']:,.0f} kN", f"{c['cap']:,.0f} kN", f"{c['cap']/c['load']:.1f}", f"{c['need']:.1f}", f"{c['old']/c['load']:.2f}" + (" FAILS" if c["old"]/c["load"] < c["need"] else "") if c["old"] else "") for c in fb.footings()], [80, 34, 34, 22, 22, 50], 2.9, 6)
    lines(s, 20, 164, ["The first caissons were too small. With one sphere flooded they would have sunk into the clay. They are now 3 m across and 10 m deep.", "New spoke braces tie the hub's legs to the ring, so ground movement goes through the frame and not through the crew trunks.", "Low stresses in decks, straps and hoops are deliberate: stiffness, handling and fatigue will govern there, not strength.", "Not checked here: welds and joints, fatigue over many dives, dropped objects, lifting points, docking impact, soil settlement and scour, and sphere to trunk joints.", "These are beam, plate and column formulas. A real design needs finite-element analysis, a soil survey and a licensed structural engineer."]); out.append(s)
    ST = ("keel", "frame", "ballast", "release"); fr = lambda g, nm: (g in ST and "door" not in nm.lower()) or (g == "pressure") or nm in ("Main propulsor duct",)
    s = Sheet("S-101", "Submarine: structural framing", 200); k = 5; lo, hi = s.outside(sub, (0, 1, 0), (0, 0, 1), 242, 74, k, "Side view, skin and foam removed, looking to port", fr)
    for x, z, tx, ty, l in ((0, -3.05, 150, 126, "Keel girder"), (-29, .9, 80, 44, "Tail longerons"), (7.4+1.05, 2.5, 300, 40, "Hoops, two to a sphere"), (-1.4, 4.7, 214, 40, "Foam strap"), (6.6, -4.3, 300, 118, "Drop rack hanger"), (13, 4.6, 330, 46, "Ring frame"), (-35.2, -1.2, 66, 104, "Tail release ring")): s.note(242+x*k, 74-z*k, tx, ty, l)
    s.outside(sub, (0, 0, 1), (0, -1, 0), 242, 172, k, "From below", fr); s.bar(24, 252, k, 5); swatch(s, 24, 212, [("keel", "New titanium structure"), ("frame", "Ring frames"), ("release", "Release rings and collars"), ("ballast", "Drop ballast")])
    lines(s, 130, 226, ["The chain of spheres and trunks is the backbone. Two box keels under it carry the boat on dry blocks and hold the racks.", "Keels stop at frame -18.6 so a flooded sphere 7 can fall through the belly doors."]); out.append(s)
    s = Sheet("S-102", "Submarine: structural sections", 100); k = 10; w_ = lambda g, nm: g in ("pressure", "collar", "keel", "frame", "foam", "ballast", "bearing", "deck", "fairing_port", "fairing_starboard", "release")
    for i, (x, t_) in enumerate(((8.45, "At a sphere hoop, S3"), (12.995, "At a ring frame"), (17.80, "Bow rack hanger"), (.95+fbx(), "At a foam strap"), (-22.2, "Belly doors, sphere 7"), (-27.1, "Stern rack hanger"))): s.view(sub, "section-x", x, 74+(i % 3)*134, 68+(i//3)*122 - (6 if i > 2 else 0), k, t_, w_, labels=False)
    s.bar(330, 262, k, 1); swatch(s, 150, 66, []); out.append(s)
    s = Sheet("S-103", "Submarine: deck panels and brackets", 75); k = 1000/75
    for i, (o, c) in enumerate(SUBX.items()): X_ = (60+(i % 4)*98+(49 if i > 3 else 0), 60+(i//4)*104); disc(s, N1, c, *X_, k, -1.04, 3., ("pressure", "deck"), fill=PALE); disc(s, N1, c, *X_, k, -1.12, 3., ("bearing",), o, f"Deck {i+1}")
    lines(s, 20, 236, ["80 mm aluminum sandwich panel, 5 mm faces, in lift-out sections. White openings are for ducts, pipes and cables. Orange: twelve slip brackets to a deck.", f"No beams, so the space below stays open for services. Sag is {fb.deck('sub')['sag_mm']:.0f} mm under 5 kPa over the whole deck; the limit is {fb.deck('sub')['limit_mm']:.0f} mm. Bow is to the right."]); s.bar(330, 262, k, 1); out.append(s)
    base = lambda g, nm: g in ("foot", "frame") and not re.search("eactor|skid|aft|yard|Tank", nm); s = Sheet("S-201", "Station: foundation plan", 250, "Benthos"); k = 4
    s.outside(sta, (0, 0, -1), (0, 1, 0), 170, 124, k, "Caissons, legs and braces, north up", base); s.bar(24, 252, k, 5); R = sum(1 for e in sta.f.by_type("IfcFooting") if e.Name.startswith("Suction")); s.table(322, 30, ["Mark", "Size", "No."], [("Sphere caisson", f"{fb.CAN['d']:.0f} m x {fb.CAN['L']:.0f} m", R), ("Cradle caisson", "2.4 m x 4 m", 4), ("Pad caisson", "2 m pad", 2), ("Reactor caisson", "5.2 m x 4 m", 2)], [32, 28, 10], 2.7, 5.6)
    lines(s, 322, 70, ["Reactor caissons stand outside", "this plan. See B-101.", "", "Each caisson lands under its own", "weight. Pumps then draw the water", "out and the sea pushes it in.", "Pumping water back lifts it out."], 5.4, 2.8); c = STAC["R1"]; s.dim(170, 170+15*k, 20, "15.0 m"); out.append(s)
    s = Sheet("S-202", "Station: framing elevation and soil", 200, "Benthos"); k = 5; el = lambda g, nm: (base(g, nm) and "Cradle" not in nm and "Pad" not in nm) or (g in ("pressure", "collar", "dock") and "saddle" not in nm); y0 = 112
    s.b.append(f'<rect x="12" y="{y0}" width="396" height="{11.5*k}" fill="#efe7d8"/>'); s.outside(sta, (0, 1, 0), (0, 0, 1), 200, y0, k, "Looking north", el); s.line(12, y0, 408, y0, .5, "#8a7a5c"); s.vdim(y0, y0+10*k, 392, "10 m"); s.vdim(y0-11*k, y0, 392, "11 m"); s.t(16, y0+5, "Clay", 2.8, 700)
    s.table(20, 196, ["Depth in clay", "Strength", "One caisson holds"], [(f"{d_} m", f"{fb.CLAY['su0']+fb.CLAY['k']*d_:.0f} kPa", f"{fb.caisson(d_):,.0f} kN") for d_ in (2, 4, 6, 8, 10)], [30, 26, 40], 2.8, 5.4); L_ = fb.station_loads()
    s.table(130, 196, ["Load on one caisson", "kN"], [("Sphere at rest", f0(L_["net"]/3)), ("0.2 g earthquake", f0(L_["leg_quake"])), ("Sphere flooded", f0(L_["flooded"]/3))], [50, 20], 2.8, 5.4); lines(s, 216, 196, ["Raking legs are 640 mm tubes with 50 mm walls.", "Braces are 440 mm tubes at or just under the saddles.", "The spokes from hub to ring are new on this issue.", "Depths of 10 m need a soil survey to confirm."]); s.bar(24, 262, k, 5); out.append(s)
    for no, nm, z, zb, ow, tt in (("S-203", "main", 10.10, 10.0, "A", "Main deck"), ("S-204", "lower", 7.95, 7.84, "B", "Lower deck")):
        s = Sheet(no, f"Station: {nm} deck panels and brackets", 100, "Benthos"); k = 10; G_ = [(o, c) for o, c in STAC.items() if nm == "main" or o != "D1"]
        for i, (o, c) in enumerate(G_): X_ = (60+(i % 4)*98+(49 if i > 3 and len(G_) == 7 else 0), 60+(i//4)*104); disc(s, N2, c, *X_, k, z, 4.2, ("pressure", "deck"), fill=PALE); disc(s, N2, c, *X_, k, zb, 4.2, ("bearing",), o if o == "D1" else o + ow, f"{o} {nm} deck")
        d_ = fb.deck(nm); lines(s, 20, 236, [f"100 mm steel sandwich panel, 5 mm faces, for {fb.DECK[nm]['q']:.0f} kPa. Sag {d_['sag_mm']:.0f} mm, limit {d_['limit_mm']:.0f} mm. " + ("The square opening takes the ladder to the lower deck. Dock 2 matches Dock 1." if nm == "main" else "White openings are for pipes and cables."), "Orange: slip brackets welded to the sphere. The deck is not fixed to the hull anywhere. North is up."]); s.bar(330, 262, k, 1); out.append(s)

    # ---------- finishes ----------
    COV = collections.defaultdict(dict)
    for m in (sub, sta):
        for e in m.f.by_type("IfcCovering"):
            p = ue.get_psets(e)["Massing_Subsea"]
            if p.get("Finish"): COV[e.Name.split(" ")[0]][p["Finish"]] = (p["Area_m2"], e.GlobalId, m)
    room = {r[1]: r[0] for m in (sub, sta) for r in m.rooms}
    key = lambda pre, used: [(fb.FIN[c][1], f"{c}  {fb.FIN[c][0]}") for c in fb.FIN if c[0] in pre and c in used]
    def plans(no, title, net, L, k, z, lay, rad, scale, notes, used_, file, name):
        s = Sheet(no, title, scale, file); G_ = list(L)
        for i, (o, own, c) in enumerate(G_):
            X_ = (60+(i % 4)*98+(49 if i > 3 and len(G_) == 7 else 0), 58+(i//4)*100); tg = [t_ for t_ in lay if net]
            disc(s, net, c, *X_, k, z[0], rad, ("pressure", "collar"), fill=PALE); disc(s, net, c, *X_, k, z[1], rad, tuple(fb.TAGS), own)
            disc(s, net, c, *X_, k, z[2], rad, lay, fill=PALE, edge=.1); s.t(X_[0], X_[1]+rad*k+4.6, f"{own.replace('Hub', 'Hub ')}  {room[own]}", 2.8, 700, "middle"); code = " ".join(fb.ROOM[own].split()); s.t(X_[0], X_[1]+rad*k+8.8, code, 2.7, 400, "middle")
        U = {q for _, own, _ in G_ for q in fb.ROOM[own].split()}; K_ = key(used_, U); swatch(s, 20, 226, K_[:4]); swatch(s, 150, 226, K_[4:8]); lines(s, 20, 254, notes, 5, 2.8); s.bar(330, 262, k, 1); out.append(s); return s
    sb = [(o, o, c) for o, c in SUBX.items()]
    s = plans("A-101", "Submarine: floor and wall finishes", N1, sb, 12, (.05, -.996, -.6), ("fitout", "plant"), 2.98, 83, ["Outer ring is the wall lining at bench height, 45 mm thick. Bow is to the right. Floor stops 12 mm short of the hull lining so the hull can move."], "FW", "Ondine", "")
    for (i, (o, own, c)) in enumerate(sb): X_ = (60+(i % 4)*98+(49 if i > 3 else 0), 58+(i//4)*100); disc(s, N1, c, *X_, 12, .05, 2.98, tuple(t_ for t_ in fb.TAGS if t_[:3] == "wl_"), own); disc(s, N1, c, *X_, 12, -.2, 2.98, ("curtain",), own)
    for no, lv, z, lay in (("A-201", "A", (11.35, 10.154, 10.6), ("fitout", "plant")), ("A-202", "B", (9.0, 8.004, 8.6), ("fitout", "plant"))):
        L = [(o, o + lv if o != "D1" else o, c) for o, c in STAC.items() if lv == "A" or o != "D1"]; s = plans(no, f"Station {'main' if lv == 'A' else 'lower'} deck: floor and wall finishes", N2, L, 9.5, z, lay, 4.2, 105, ["Outer ring is the wall lining, 45 mm thick. North is up. " + ("Dock 2 matches Dock 1." if lv == "A" else "Blue arcs are privacy curtains at the toilets and showers.")], "FW", "Benthos", "")
        for i, (o, own, c) in enumerate(L): X_ = (60+(i % 4)*98+(49 if i > 3 and len(L) == 7 else 0), 58+(i//4)*100); disc(s, N2, c, *X_, 9.5, z[0], 4.2, tuple(t_ for t_ in fb.TAGS if t_[:3] == "wl_"), own); disc(s, N2, c, *X_, 9.5, z[0], 4.2, ("curtain",), own)
    SYM = {"mist head": ("M", "#d8262c"), "smoke detector": ("S", "#e07a00"), "gas sensor (O2, CO2, CO, H2)": ("G", "#e07a00"), "siren and strobe": ("A", "#e07a00")}
    for no, t_, net, L, k, z, rad, sc, zlo in (("A-102", "Submarine: reflected ceiling plan", N1, sb, 12, 1.62, 2.98, 83, 1.0), ("A-203", "Station main deck: reflected ceiling plan", N2, [(o, o + "A" if o != "D1" else o, c) for o, c in STAC.items()], 9.5, 13.0, 4.2, 105, 11.9)):
        s = Sheet(no, t_, sc, "Ondine" if net is N1 else "Benthos")
        for i, (o, own, c) in enumerate(L):
            x0, y0 = (60+(i % 4)*98+(49 if i > 3 and len(L) == 7 else 0), 58+(i//4)*100); disc(s, net, c, x0, y0, k, c[2]+.05, rad, ("pressure", "collar"), fill=PALE); zc = z if o != "D1" else c[2]+1.5
            code = [q for q in fb.ROOM[own].split() if q[0] == "C"][0]; ri_ = 2.8 if net is N1 else 3.0 if o == "D1" else 4.0; r_ = math.sqrt((ri_-.05)**2 - (zc-c[2])**2); s.b.append(f'<circle cx="{x0}" cy="{y0}" r="{r_*k:.2f}" fill="{FILL[fb.FIN[code][1]]}" stroke="#16262c" stroke-width=".2"/>')
            for ow, tag, me, e in net.E:
                if ow != o or me.bounds[1][2] < zlo + (c[2] - (11 if net is N2 else 0)): continue
                nm = INSIDE.sub("", e.Name); m_ = me.bounds.mean(0); x, y = x0+(m_[0]-c[0])*k, y0-(m_[1]-c[1])*k
                if nm in SYM: q, col = SYM[nm]; s.b.append(f'<circle cx="{x:.2f}" cy="{y:.2f}" r="1.5" fill="#fff" stroke="{col}" stroke-width=".35"/>'); s.t(x, y+.75, q, 2.1, 700, "middle", col)
                elif nm in ("light", "diffuser", "return grille"): a, b = me.bounds[:, :2]; s.rect(x0+(a[0]-c[0])*k, y0-(b[1]-c[1])*k, (b[0]-a[0])*k, (b[1]-a[1])*k, "#ffe27a" if nm == "light" else "#bfe3ee", "#16262c", .2)
            s.t(x0, y0+rad*k+4.6, f"{own.replace('Hub', 'Hub ')}  {room[own]}", 2.8, 700, "middle"); s.t(x0, y0+rad*k+8.8, code, 2.7, 400, "middle")
        swatch(s, 20, 226, key("C", ("C1", "C2")) + [("#ffe27a", "Light, own battery for two hours"), ("#bfe3ee", "Air diffuser")]); lines(s, 150, 226, ["M mist head    S smoke detector    G gas sensor    A siren and strobe"] + (["Lower decks have no ceiling panels. The deck above is painted white and services stay in reach."] if net is N2 else ["Bow is to the right."]) + ["The ceiling is the top of the sphere, lined the same way as the walls. Ducts and trays hang below it, in view."]); s.bar(330, 262, k, 1); out.append(s)
    s = Sheet("A-301", "Interior sections: linings, decks and furniture", None)
    def cut(net, c, cx, cy, k, ax, rad, title):
        o_ = 1-ax; order = ("pressure", "collar", "deck", "bearing") + fb.TAGS + ("keel", "plant", "fitout", "hatch")
        for t_ in order:
            for g, cl, me in net.m.bake:
                if net.m.g[g] != t_ or np.hypot(*(me.bounds.mean(0)[:2]-c[:2])) > rad+1.2 or not me.bounds[0][o_] < c[o_]+.13 < me.bounds[1][o_]: continue
                sec = me.section(plane_origin=c + np.eye(3)[o_]*.13, plane_normal=np.eye(3)[o_])
                if sec is None: continue
                R_ = [[(cx+(v[ax]-c[ax])*k, cy-(v[2]-c[2])*k) for v in d_ if np.linalg.norm(v-c) < rad+.7] for d_ in sec.discrete]; R_ = [q for q in R_ if len(q) > 2]
                if R_: s.path(R_, FILL.get(t_, "#ccc"), .1)
        s.cap(cx, cy+rad*k+9, title)
    cut(N1, SUBX["S5"], 82, 92, 21, 1, 2.98, "S5 galley and mess, 1:48"); cut(N1, SUBX["S6"], 210, 92, 21, 1, 2.98, "S6 berthing, 1:48"); cut(N2, STAC["R5"], 336, 92, 15, 0, 4.2, "Station R5 cabins, 1:67")
    s.table(20, 184, ["Keeping warm and dry", "Submarine sphere", "Station sphere"], [("Hull temperature", "2 C", "2 C"), ("Room", "21 C, 50% humidity", "21 C, 50% humidity"), ("Dew point", f"{wS['dew']:.0f} C", f"{wS['dew']:.0f} C"), ("Face of the lining", f"{wS['face']:.0f} C, stays dry", f"{wS['face']:.0f} C, stays dry"), ("Heat lost, bare hull", f"{wS['bare_kw']:.0f} kW", f"{fb.warmth(4)['bare_kw']:.0f} kW"), ("Heat lost, lined", f"{wS['loss_kw']:.1f} kW", f"{fb.warmth(4)['loss_kw']:.1f} kW")], [48, 44, 44], 2.8, 5.6)
    lines(s, 170, 184, ["Lining: 2 mm panel on 43 mm foil-faced polyimide foam. The foil is the vapor barrier; every joint must be taped,", "because damp air that gets behind it will condense, soak the foam and hide corrosion.", f"People and equipment give off 0.8 to 1.6 kW in a submarine sphere, about what the lined hull loses ({wS['loss_kw']:.1f} kW).", "So the coolers will often idle, and the coldest rooms need a small heater.", "Still open: cold spots at hatches, windows and hull fittings, and proof that every product passes marine fire,", "smoke and toxicity tests in a sealed cabin."]); out.append(s)
    s = Sheet("A-401", "Finish schedule"); R = []; tot = collections.Counter()
    for own, codes in fb.ROOM.items():
        ar = COV[own]; f_ = codes.split(); [tot.update({c: a[0]}) for c, a in ar.items()]; g = lambda p: next((f"{c}  {ar[c][0]:.0f} m2" for c in f_ if c[0] == p and c in ar), "Painted deck above"); R.append((own.replace('Hub', 'Hub '), room[own], g("F"), g("W"), g("C"), f"{ar['I1'][0]:.0f} m2" if "I1" in ar else ""))
    s.table(20, 24, ["Room", "Name", "Floor", "Walls", "Ceiling", "Insulation"], R, [14, 62, 26, 26, 36, 24], 2.6, 9); s.table(222, 24, ["Code", "Finish", "Area", "Weight"], [(c, fb.FIN[c][0], f"{tot[c]:.0f} m2", f"{tot[c]*fb.FIN[c][2]/1e3:.1f} t") for c in fb.FIN], [14, 88, 26, 22], 2.8, 6.6)
    for i, c in enumerate(fb.FIN): s.rect(376, 24+6.6*(i+1)-3.4, 10, 4.4, FILL[fb.FIN[c][1]], "#16262c", .15)
    lines(s, 222, 112, ["Choices and why", "Wool, rubber, resin and metal: low smoke and little to give off into sealed air.", "Stainless and coved resin wherever there is water, food or samples.", "Wool fabric and carpet tile where people sleep, to cut noise.", "Ribbed plate where feet are wet or loads are heavy.", "No solvent paints or glues after the hatches are shut for the first time.", "Panels lift off one at a time, so the hull weld map can be inspected every refit.", "", "Colors on these sheets are the proposed colors. Areas are measured from the IFC models,", "after openings for doors, pipes and fixed furniture."]); s.b = [q.replace('font-weight="400" text-anchor="start" fill="#16262c">Choices and why', 'font-weight="700" text-anchor="start" fill="#16262c">Choices and why') for q in s.b]; out.append(s)
    s = Sheet("A-402", "Hatch and window schedule"); R = collections.Counter()
    for m, w_ in ((sub, "Submarine"), (sta, "Station")):
        for e in m.f.by_type("IfcDoor"): R[(w_, e.Name, f"{(e.OverallWidth or 0)*1e3:.0f} mm")] += 1
    use = {"Pressure hatch": "Between spheres; shuts each one off", "Lock hatch": "Docking lock, one at each end", "Escape hatch": "Into an escape pod", "Deck hatch cover": "Flush cover, takes foot traffic", "Lander hatch": "Cargo lander"}
    s.table(20, 26, ["Vessel", "Hatch", "Clear opening", "No.", "Use"], [(a, b, c, v, use.get(b, "")) for (a, b, c), v in sorted(R.items())], [34, 44, 34, 16, 90], 3, 7); s.table(20, 104, ["Vessel", "Window", "Size", "No.", "Notes"], [("Submarine", "Conical acrylic viewport", "200 mm inside, 400 mm outside", sum(e.Name.startswith("Conical") for e in sub.f.by_type("IfcWindow")), "Clear 60 mm shield outside each; lining flares back 160 mm around it")], [34, 52, 60, 16, 110], 3, 7)
    lines(s, 20, 130, ["Every hatch opens by hand from both sides, with a sight glass and a valve to even out the pressure before it moves.", "Hatch rims are bare metal at sea temperature. They get a clip-on insulated cover when shut and a heated strip at the floor.", "Glow-in-the-dark markers go on every hatch rim, ladder and air locker. They are not modeled."]); out.append(s)

    # ---------- power ----------
    s = Sheet("E-101", "Submarine: power one-line diagram"); A, B_ = "#4a9331", "#8e44ad"; prop = {r["kn"]: r["kw"] for r in n.range_table()}
    for sg, c, L, nm in ((0, A, "A", "port"), (1, B_, "B", "starboard")):
        X_ = lambda x, w=0: x if not sg else 420 - x - w; bx = lambda x, y, w, h, a, b="", f="#fff": box(s, X_(x, w), y, w, h, a, b, f); ar = lambda P, w=.6: arrow(s, [(X_(x), y) for x, y in P], c, w)
        bx(20, 24, 46, 16, f"Forward batteries {L}", f"{10*3/7:.1f} MWh, {nm} pod", "#d7ecd0"); bx(72, 24, 46, 16, f"Aft batteries {L}", f"{10*4/7:.1f} MWh, {nm} pod", "#d7ecd0"); bx(124, 24, 40, 16, "Charging pad", "250 kW, dock only", "#f1ead2"); ar([(43, 40), (43, 54)]); ar([(95, 40), (95, 54)]); ar([(144, 40), (144, 54)])
        x = X_(20, 150); s.rect(x, 54, 150, 5, c, c); s.t(x+75, 57.6, f"Battery bus {L}, 1 kV DC", 3, 700, "middle", "#fff")
        for i, (a, b) in enumerate((("Main motor, half", "1,000 kW winding"), ("Pod thruster", "500 kW"), ("Tunnel thrusters", "Three of six"), ("Arms, ROV, lights", "Work loads"))): q = 20 + i*35; bx(q, 78, 32.5, 15, a, b); ar([(q+16, 59), (q+16, 78)])
        ar([(165, 59), (165, 108)]); x = X_(20, 150); s.rect(x, 108, 150, 5, c, c); s.t(x+75, 111.6, f"Service header {L}, outside the spheres", 3, 700, "middle", "#fff"); s.b.append(f'<polyline points="{X_(170)},110.5 {X_(178)},110.5 {X_(178)},134 {X_(186)},134" fill="none" stroke="{c}" stroke-width=".7" stroke-dasharray="2 1.2"/>')
        for i in range(7): q = 20 + i*21.6; bx(q, 128, 19, 13, f"S{i+1} {L}"); ar([(q+9.5, 113), (q+9.5, 128)], .45)
    box(s, 186, 124, 48, 20, "Bus tie, S4", "Normally open", "#f9dcbf"); s.t(210, 74, "Port and starboard share nothing", 3, 700, "middle"); s.t(210, 79, "but the tie in S4.", 3, 400, "middle")
    D_ = {k_: v for k_, v in prop.items()}; s.table(20, 160, ["What the boat is doing", "Power", "Lasts on 16 MWh"], [(f"{a}, {kn} knots", f"{f0(D_[kn])} kW", f"{f0(16e3/D_[kn])} h") for a, kn in (("Survey", 3), ("Transit", 5), ("Hurry", 8), ("Leaving fast", 14))] + [("Sitting still, ship services only", f"{n.HOTEL} kW", f"{16e3/n.HOTEL/24:.1f} days"), ("One side lost, services only", f"{n.HOTEL} kW", f"{8e3/n.HOTEL/24:.1f} days")], [66, 28, 36], 2.9, 6)
    lines(s, 170, 160, ["Each sphere has a board on both sides, and either board can run it.", "Alternate lights sit on A and B. Every light has its own two-hour battery.", f"Charging: two contactless pads on the dock, 500 kW together, {n.charge_hours():.0f} hours from 20% to full.", "Drop either half of a pod, or both, and the other side still has power.", "", "Drawn but not yet modeled: the feeders to motors, thrusters, arms, vehicles and sonar.", "The emergency battery has a place in S4 but no size. It needs one.", "Fault currents, breaker settings, voltage drop and arc-flash have not been worked out."]); out.append(s)
    s = Sheet("E-102", "Station: power budget and what happens when a source fails"); L_, So = n.LOADS, n.SOURCES; nd = L_["hotel"]+L_["compute"]+L_["charge_single"]
    y = s.table(20, 26, ["Load", "kW", "If only one source is left"], [("Ship services: air, water, heat, light", L_["hotel"], "Kept"), ("Compute vessels", L_["compute"], "Kept, first to be cut by hand"), ("Charging the submarine", L_["charge"], f"Held to {L_['charge_single']} kW"), ("Of which life safety", L_["safety"], "Last to drop")], [80, 20, 60], 3, 6.4)
    s.table(212, 26, ["Source", "kW", "Side", "Moving parts"], [("Reactor module A", So["reactor_a"], "A", "One turbine"), ("Reactor module B", So["reactor_b"], "B", "One turbine"), ("Shore cable", So["cable"], "B", "None here"), ("Wave and solar raft", So["raft"], "A", "On the surface"), ("Thermoelectric bypass, each reactor", 60, "A, B", "None"), ("Batteries, 40 MWh", "", "A, B", "None")], [70, 20, 20, 50], 3, 6.4)
    full = L_["hotel"]+L_["compute"]+L_["charge"]; rows = [("Everything running", 3060, full), ("Reactor A down", 2060, full), ("Reactor B down", 2060, full), ("Shore cable cut", 2060, full), ("Both reactors down", 1060, nd), ("One reactor alone", 1000, nd), ("Surface raft only", 60, L_["safety"])]; s.t(20, 84, "Supply against demand, kW", 3.6, 700)
    for i, (a, sup, dem) in enumerate(rows): yy = 92 + i*13; s.t(20, yy+5, a, 3); s.rect(80, yy, sup*.085, 4.4, "#8fc27f", "none"); s.rect(80, yy+4.8, dem*.085, 4.4, "#e2572b", "none"); s.t(82+sup*.085, yy+3.6, f0(sup), 2.7); s.t(82+dem*.085, yy+8.4, f0(dem), 2.7)
    s.rect(20, 188, 5, 3.4, "#8fc27f", "none"); s.t(27, 191, "Supply", 2.8); s.rect(48, 188, 5, 3.4, "#e2572b", "none"); s.t(55, 191, "Demand", 2.8)
    lines(s, 20, 202, [f"With every source gone, the batteries hold life safety for {n.BATT_KWH*.8/L_['safety']/24:.0f} days, and four days of oxygen candles sit in each sphere beyond that.", "Sources on side A and side B share no trench, yard or ring main. There is no tie between them; each load picks a side.", "The one-line diagram is M-101. Routes inside the spheres are on E-301 and E-302, and outside them on M-312.", "Not yet worked out: fault currents, protection settings, grounding of the DC system, harmonics from the converters and black start of a reactor from the batteries."]); out.append(s)
    return out
def fbx(): return n.FOAM_X - 4.6 + 2.2 - .95 
