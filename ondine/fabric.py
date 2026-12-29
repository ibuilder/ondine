"""Structure around and inside the pressure hulls, and the finishes that line them.

Rules the layout keeps: nothing but the welded brackets is fixed to a sphere's shell; a sphere shrinks as the boat dives, so decks
rest on slip pads and only sphere 4 is held fore and aft; there are no beams under the decks, because that space is full of services;
every lining panel comes off, so the hull behind it can be inspected. Members and panels are cut around what is already there.
"""
import math, re
import numpy as np, manifold3d
from . import naval
G = 9.81; TI, S355, AL = 828., 355., 240.                            # yield, MPa; aluminium 6082-T6
# ---------- structural sums (kN, m, MPa) ----------
DECK = dict(sub=dict(r=2.555, h=.08, face=.005, E=70e9, y=AL, q=5.0, rho=2.70), main=dict(r=3.836, h=.10, face=.005, E=205e9, y=S355, q=5.0, rho=7.85), lower=dict(r=2.478, h=.10, face=.005, E=205e9, y=S355, q=10.0, rho=7.85))
KEEL = dict(y=3.25, z=-3.05, w=.30, h=.45, t=.02, x0=-18.6, x1=16.2); LONG = dict(d=.25, t=.02); STRAP = dict(w=.20, t=.015, n=6); HOOP = dict(w=.12, t=.06); BLOCKS = 7.4
CAN = dict(d=3.0, L=10.0, t=.05, mat=1.8)                              # suction caissons under the spheres
CLAY = dict(su0=2.0, k=1.5, alpha=.5, Nc=9.0)                          # soft abyssal clay: strength grows 1.5 kPa a metre. Assumed, no survey
def deck(kind):
    """Sandwich panel, simply supported round its edge."""
    d = DECK[kind]; nu = .3; core = d["h"] - d["face"]; w = d["q"] + 2*d["face"]*d["rho"]*G + .1; r = d["r"]; M = (3+nu)/16*w*r*r; D = d["E"]*core**2*d["face"]/(2*(1-nu*nu)); s = M*1e3/(core*d["face"])/1e6; f = (5+nu)/(64*(1+nu))*w*1e3*r**4/D
    return dict(w=w, stress=s, sf=d["y"]/s, sag_mm=f*1e3, limit_mm=2*r/360*1e3, total_kn=w*math.pi*r*r, mass_t=(2*d["face"]*d["rho"] + .006)*math.pi*r*r)
def box_z(w, h, t): return (w*h**3 - (w-2*t)*(h-2*t)**3)/12/(h/2)
def tube_z(d, t): return math.pi/32*(d**4 - (d-2*t)**4)/d
def tube_a(d, t): return math.pi/4*(d*d - (d-2*t)**2)
def shrink(ri, t, E, p, nu=.3): r = ri + t/2; return (1-nu)*p*r/(2*t*E)*r          # radius lost, m
def moves():
    """How far the hull shortens on a dive, and so how far each cradle has to slide."""
    p = naval.pressure(6000); d = shrink(2.8, .18, 114e3, p); tr = p*(1-.6)*.72**2/(.72**2-.6**2)/114e3*1.47; step = 2*d + tr; keel = p*(1-.6)/114e3
    return dict(radius_mm=d*1e3, station_mm=shrink(4., .2, 205e3, naval.pressure(4000))*1e3, slide_mm=[abs(3-i)*(step - keel*7.4)*1e3 for i in range(7)], whole_mm=6*(step - keel*7.4)*1e3)
def caisson(L=None, d=None):
    L, d = L or CAN["L"], d or CAN["d"]; c = CLAY; return c["Nc"]*(c["su0"] + c["k"]*L)*math.pi*d*d/4 + c["alpha"]*(c["su0"] + c["k"]*L/2)*math.pi*d*L          # kN, one
def station_loads():
    w = naval.rho_sea(4000); net = naval.module_net()*G; flood = naval.ball(4.0)*w*G; m = naval.module_net() + naval.ball(4.2)*w; quake = .2*(m + .5*naval.ball(4.2)*w)*G
    return dict(net=net, flooded=net + flood, quake=quake, leg_quake=net/3 + 7*quake*11/(7-1)/(15/2)/3)      # rocking of the whole ring, shared by six outer spheres in proportion to distance
SKIN = (2*.003*1.8 + .054*naval.FOAM)/.06                              # t/m3: two 3 mm glass-and-carbon faces on a deep-rated foam core
OUTER = [("Keel, stringers, longerons, hoops, hangers", 7.0, 4.43, "keel"), ("Ring frames", .9, 4.43, "frame"), ("Outer skin and belly doors", 99.6, SKIN, "fairing"), ("Battery pod shells", 29.4, SKIN, "shell"), ("Fins and pylons, foam filled", 34.7, .75, "fin"), ("Guards", .33, 4.43, "guard")]       # m3 taken off the model, t/m3
def outer():
    w = naval.rho_sea(6000); m = sum(v*r for _, v, r, _ in OUTER); return dict(mass=m, net=m - w*sum(v for _, v, *_ in OUTER), allowed=66*(1 - w/2.2))
def dry(): return naval.balance()["mass"] - 66 + outer()["mass"]
def interior():
    """What fills the 56 t interior allowance, t."""
    from . import services as sv; A = 4*math.pi*2.75**2; fin = 3.6
    R = [("Decks", 7*deck("sub")["mass_t"]), ("Deck brackets", 7*.05*7.9), ("Finishes and insulation", fin), ("Services", sv.sub_mass())]; return R + [("Left for furniture, crew, stores and gear", naval.OUTFIT - sum(v for _, v in R))]
def checks():
    """Name, load case, stress, limit, factor, factor needed."""
    out = []; add = lambda n, c, s, y, need=1.5: out.append(dict(name=n, case=c, stress=s, limit=y, sf=y/s, need=need)); b = naval.balance(); W = dry()*G; K = KEEL
    w = W/(K["x1"]-K["x0"])/2; add("Keel girder", f"Dry on blocks {BLOCKS} m apart, whole boat {dry():,.0f} t", w*BLOCKS**2/10/box_z(K["w"], K["h"], K["t"])/1e3, TI)
    Zt = math.pi/32*(1.44**4 - 1.2**4)/1.44; add("Trunks, spheres as one beam", "On the surface in waves, weight x length / 35", W*61.7/35/Zt/1e3, TI)
    add("Trunk holding an end sphere", "Dry, sphere 1 or 7 hung from its trunk", ((naval.ball(2.98)-naval.ball(2.8))*4.43 + 8)*G*3.7/Zt/1e3, TI)
    M = (24*(36-18.6) + 36*(28-18.6) + 6*14.4)*G; F = M/(4.4*math.sin(math.radians(30)))/2; add("Tail longeron", "Dry, tail and stern rack unsupported", F/tube_a(LONG["d"], LONG["t"])/1e3, TI)
    I = math.pi/64*(LONG["d"]**4 - (LONG["d"]-2*LONG["t"])**4); add("Tail longeron, buckling", "Same load, 5.4 m bay", F, math.pi**2*114e6*I/5.4**2); out[-1]["unit"] = "kN"
    foam = next(i for i in b["items"] if i[0] == "Syntactic foam"); add("Foam strap", f"Foam pulling up {foam[2]-foam[1]:.0f} t", (foam[2]-foam[1])*G/STRAP["n"]/2/(STRAP["w"]*STRAP["t"])/1e3, TI)
    wt = naval.rho_sea(6000); add("Sphere hoop", "One sphere flooded, 72 t down on two hoops", 72*G/4/(HOOP["w"]*HOOP["t"])/1e3, TI)
    pod = naval.PODS/2*(1-wt/2.0)*G; add("Battery pod pylon", f"Pod pulling down {pod/G:.0f} t, 1.1 m out", 1.25*pod/2*1.1/(3.2*.012*.45)/1e3, TI)
    for n, k_ in (("Submarine deck panel", "sub"), ("Station main deck panel", "main"), ("Station lower deck panel", "lower")): d = deck(k_); add(n, f"{DECK[k_]['q']:.0f} kPa over the whole deck", d["stress"], DECK[k_]["y"])
    L = station_loads(); Zl = tube_z(.64, .05); add("Raking leg", "0.2 g sideways, legs bent", L["quake"]/3*7.5/2/Zl/1e3 + L["leg_quake"]/tube_a(.64, .05)/1e3, S355, 1.3); add("Raking leg, sphere flooded", "Weight of 280 t of water added", L["flooded"]/3/tube_a(.64, .05)/1e3, S355)
    return out
def footings():
    L, c = station_loads(), caisson()
    old = caisson(4.0, 2.2)
    return [dict(name="Sphere caisson, normal", load=L["net"]/3, cap=c, need=2.0, old=old), dict(name="Sphere caisson, sphere flooded", load=L["flooded"]/3, cap=c, need=1.3, old=old), dict(name="Sphere caisson, 0.2 g earthquake", load=L["leg_quake"], cap=c, need=1.3, old=old),
            dict(name="Reactor caisson, normal", load=((naval.ball(2.73)-naval.ball(2.6))*7.85 + 60 - naval.ball(2.73)*1.046)*G, cap=caisson(4.0, 5.2), need=2.0, old=None)]
# ---------- warmth ----------
LINING = dict(t=.045, k=.035, inside=8.0)
def warmth(ri, tin=21., tsea=2., rh=.5):
    U = 1/(1/LINING["inside"] + LINING["t"]/LINING["k"]); A = 4*math.pi*ri*ri; g = math.log(rh) + 17.62*tin/(243.12+tin); dew = 243.12*g/(17.62-g)
    return dict(U=U, area=A, loss_kw=U*A*(tin-tsea)/1e3, bare_kw=LINING["inside"]*A*(tin-tsea)/1e3, face=tin - U*(tin-tsea)/LINING["inside"], dew=dew)

# ---------- finishes ----------
FIN = {"F1": ("Studded rubber sheet, 8 mm", "fl_rubber", 7.0), "F2": ("Seamless resin, coved at the edge, 8 mm", "fl_resin", 9.0), "F3": ("Ribbed anti-slip aluminum plate, 8 mm", "fl_grip", 11.0), "F4": ("Wool carpet tile on rubber, 8 mm", "fl_wool", 5.5),
       "W1": ("Perforated aluminum, sound absorbing", "wl_perf", 4.6), "W2": ("Stainless steel 316L, sealed joints", "wl_steel", 6.8), "W3": ("Wool fabric on acoustic board", "wl_fabric", 3.6), "W4": ("Plain painted aluminum", "wl_plain", 5.8),
       "C1": ("Perforated aluminum, white", "cl_perf", 4.6), "C2": ("Plain washable aluminum, white", "cl_plain", 5.8), "I1": ("Foil-faced polyimide foam, no panel", "insul", .7)}
ROOM = dict(S1="F1 W1 C1", S2="F4 W1 C1", S3="F2 W2 C2", S4="F3 W2 C2", S5="F2 W2 C2", S6="F4 W3 C1", S7="F2 W4 C2", HubA="F4 W1 C1", HubB="F3 W4", R1A="F1 W1 C1", R1B="F3 W4", R2A="F2 W2 C2", R2B="F2 W2", R3A="F2 W2 C2", R3B="F3 W4", R4A="F3 W4 C2", R4B="F3 W4",
            R5A="F4 W3 C1", R5B="F2 W3", R6A="F1 W1 C1", R6B="F2 W2", D1="F3 W2 C2", D2="F3 W2 C2")
TAGS = tuple(v[1] for v in FIN.values()) + ("curtain",)
COLOR = dict(keel="2f8f8a", bearing="e08a2e", fl_rubber="2f5d73", fl_resin="9fb8b0", fl_grip="8b9196", fl_wool="7a5c74", wl_perf="e9e2d2", wl_steel="c3ccd0", wl_fabric="d9b98c", wl_plain="b8c9b5", cl_perf="f5f3ec", cl_plain="eef3f5", insul="d8c37a", curtain="4f86a8")
MATERIAL = dict(bearing="Stainless steel 316L with PTFE slip face", fl_rubber="Low-smoke rubber", fl_resin="Epoxy resin", fl_grip="Aluminum", fl_wool="Wool", wl_perf="Aluminum on polyimide foam", wl_steel="Stainless steel 316L on polyimide foam", wl_fabric="Wool fabric on polyimide foam", wl_plain="Aluminum on polyimide foam", cl_perf="Aluminum on polyimide foam", cl_plain="Aluminum on polyimide foam", insul="Polyimide foam", curtain="Fire-retardant woven polyester")

# ---------- fitting round what is already there ----------
def world(k):
    """Everything placed so far, as solids with their boxes."""
    from .model import man, as_mesh
    W = k.__dict__.setdefault("solid", [])
    for name, tag, q in k.log[len(W):]:
        V = as_mesh(q)[1]; W.append((name, tag, V.min(0), V.max(0), q))
    return W
def hits(k, body, skip=()):
    from .model import man, as_mesh
    M = body if isinstance(body, manifold3d.Manifold) else man(as_mesh(body)); b = np.array(M.bounding_box()); lo, hi = b[:3], b[3:]
    for name, tag, a, c, q in world(k):
        if tag in skip or (a > hi).any() or (c < lo).any(): continue
        I = M ^ man(as_mesh(q))
        if I.volume() > 1e-7: yield name, tag, I
def fit(k, body, near=None, gap=.012, skip=(), drop=.004):
    """`body` with a square opening round everything that passes through `near`, a slightly fatter copy of it. Loose crumbs are dropped."""
    from .model import man, as_mesh, unman
    M = man(as_mesh(body)); C = []
    for name, tag, I in hits(k, near if near is not None else body, skip):
        for p in I.decompose():
            b = np.array(p.bounding_box()); lo, hi = b[:3] - gap, b[3:] + gap; C.append(manifold3d.Manifold.cube(tuple(hi - lo)).translate(tuple(lo)))
    if C: M = M - manifold3d.Manifold.batch_boolean(C, manifold3d.OpType.Add)
    P = [p for p in M.decompose() if p.volume() > drop * max(M.volume(), 1e-9)]; return unman(manifold3d.Manifold.batch_boolean(P, manifold3d.OpType.Add) if len(P) > 1 else P[0]), M.volume()

def ledges(k, own, c, ri, rd, z, n=12, skip=("pressure", "deck", "collar")):
    """Brackets welded to the hull with a slip face on top. Each one moves along the rim until it finds a clear spot."""
    r0 = rd - .10; prof = lambda g=0.: [(r0-g, z-.09-g), (math.sqrt(ri*ri-(z-.09)**2)+.02, z-.09-g), (math.sqrt(ri*ri-(z-.001)**2)+.02, z-.001), (r0-g, z-.001)]; got = []; W = 9.
    seg = lambda a, g=0.: k.rev(prof(g), c, (0, 0, 1), W + 2*g*20, (math.cos(math.radians(a-W/2-g*20)), math.sin(math.radians(a-W/2-g*20)), 0))
    for i in range(n):
        for off in (0, 4, -4, 8, -8, 12, -12):
            a = 360/n*i + off
            if any(abs((a-b+180) % 360 - 180) < W + 3 for b in got): continue
            if not any(True for _ in hits(k, seg(a, .012), skip)): got.append(a); k.add("IfcMember", f"{own} deck bracket", seg(a), "bearing", "Welded to the hull; the deck slides on its PTFE face as the hull shrinks"); break
    got.sort(); gaps = [(b-a) % 360 for a, b in zip(got, got[1:] + got[:1])]; k.pads[own + f"{z:.1f}"] = (len(got), max(gaps)); return got
def dome(k, c, r1, r2, z0, z1, n=12):
    """Slice of a spherical shell between two heights."""
    A = [(math.asin(max(-1, min(1, z/r1)))) for z in (z0, z1)]; t = np.linspace(A[0], A[1], n); B = [(math.asin(max(-1, min(1, z/r2)))) for z in (z0, z1)]; u = np.linspace(B[1], B[0], n)
    return k.rev([(max(r1*math.cos(a), 0), r1*math.sin(a)) for a in t] + [(max(r2*math.cos(a), 0), r2*math.sin(a)) for a in u], c, (0, 0, 1))
def line(k, own, c, ri, code, z0, z1, ports, kind, desc=None):
    c = np.array(c, float); nm, tag, kg = FIN[code]; T = LINING["t"]; bores = [k.ext(k.circ(r + .06), c + np.array(d, float)/np.linalg.norm(d)*ri*.6, d, ri*.6) for d, r in ports]
    body = k.cut(dome(k, c, ri-.008, ri-.008-T, z0, z1), *bores); near = dome(k, c, ri-.004, ri-.012-T, z0-.004, z1+.004 if z1 < ri-.1 else z1); q, v = fit(k, body, near, skip=("pressure", "space")); a = v/T
    k.add("IfcCovering", f"{own} {kind}", q, tag, desc or "Panels come off one by one so the hull behind can be inspected", {"insulation": "INSULATION", "ceiling": "CEILING"}.get(kind, "CLADDING"), Finish=code, FinishName=nm, Area_m2=round(a, 1), Thickness_mm=round(T*1e3), Mass_kg=round(a*kg))
def floor(k, own, c, r, z, code, holes, extra=()):
    c = np.array(c, float); nm, tag, kg = FIN[code]; o = c + np.array((0, 0, z)); body = k.cut(k.ext(k.circ(r-.012), o, (0, 0, 1), .008), *[k.ext(k.circ(q), (o[0]+a, o[1]+b, o[2]-.1), (0, 0, 1), .3) for a, b, q in holes], *extra)
    q, v = fit(k, body, k.ext(k.circ(r), o + np.array((0, 0, .001)), (0, 0, 1), .012), gap=.006, skip=("pressure", "space", "deck", "fitout", "plant", "bearing"))
    k.add("IfcCovering", f"{own} floor finish", q, tag, None, "FLOORING", Finish=code, FinishName=nm, Area_m2=round(v/.008, 1), Thickness_mm=8, Mass_kg=round(v/.008*kg))
def curtain(k, own, c, items, z, h=1.9):
    """Curtain on a curved track in front of a row of washroom fixtures."""
    c = np.array(c, float); P = np.vstack([V[:, :2] for V in items]) - c[:2]; a = np.arctan2(P[:, 1], P[:, 0]); m = math.atan2(np.sin(a).mean(), np.cos(a).mean()); d = (a - m + np.pi) % (2*np.pi) - np.pi; r = np.hypot(*P.T).min() - .22; A, B = math.degrees(m + d.min()) - 6, math.degrees(m + d.max()) + 6
    body = k.rev([(r, z+.03), (r+.02, z+.03), (r+.02, z+h), (r, z+h)], c, (0, 0, 1), B-A, (math.cos(math.radians(A)), math.sin(math.radians(A)), 0)); q, v = fit(k, body, skip=("pressure", "space"))
    k.add("IfcCovering", f"{own} privacy curtain", q, "curtain", "Slides on a ceiling track in front of the toilet and shower", "CLADDING", Area_m2=round(v/.02, 1))

# ---------- submarine ----------
def submarine(k, X, slab_r, holes, view):
    from .model import hull_r
    k.phase = 9; ri, ro = 2.8, 2.98; K = KEEL; P = lambda a, r: np.array((0, r*math.cos(math.radians(a)), r*math.sin(math.radians(a)))); ex = np.array((1., 0, 0))
    for sy, nm in ((1, "port"), (-1, "starboard")):
        o = np.array((K["x0"], sy*K["y"], K["z"])); L = K["x1"] - K["x0"]; rect = lambda w, h: k.prof([(-w/2, -h/2), (w/2, -h/2), (w/2, h/2), (-w/2, h/2)])
        tube = k.cut(k.ext(rect(K["w"], K["h"]), o, ex, L, (0, 1, 0)), k.ext(rect(K["w"]-2*K["t"], K["h"]-2*K["t"]), o - ex, ex, L + 2, (0, 1, 0))); q, v = fit(k, tube, k.ext(rect(K["w"]+.02, K["h"]+.02), o, ex, L, (0, 1, 0)), gap=.03, skip=("frame",))
        k.add("IfcBeam", f"Keel girder, {nm}", q, "keel", "Titanium box, 450 by 300 by 20 mm; openings where cooling and water lines cross", "BEAM", Material="Ti-6Al-4V")
        k.add("IfcBeam", f"Forward keel arm, {nm}", k.tube((15.9, sy*3.2, -2.7), (19.95, sy*3.2, -2.7), .10, .015), "keel", None, "BEAM", Material="Ti-6Al-4V")
        for a in (0, 40):                                              # flat stringers in the depth of the ring frames
            a_ = a if sy > 0 else 180 - a; d = P(a_, 1.); k.add("IfcMember", f"Stringer, {nm}", k.ext(k.prof([(-.10, -.025), (.10, -.025), (.10, .025), (-.10, .025)]), -13.*ex + d*4.81, ex, 26., d), "keel", "Ties the ring frames and anchors the foam straps", "STRINGER", Material="Ti-6Al-4V")
        run = lambda xs, a, d_, t, n: [k.add("IfcMember", n, k.tube(u*ex + P(a if sy > 0 else 180-a, hull_r(u) - .10 - d_/2), w*ex + P(a if sy > 0 else 180-a, hull_r(w) - .10 - d_/2), d_/2, t), "keel", None, "STRINGER", Material="Ti-6Al-4V") for u, w in zip(xs, xs[1:])]
        for a in (0, 30): run((-13., -20.6, -26., -30.6, -35.1), a, LONG["d"], LONG["t"], f"Tail longeron, {nm}")
        run((-26., -30.6, -35.1), -33, LONG["d"], LONG["t"], f"Tail longeron, {nm}")
        for a in (0, 40): run((13., 16.5, 20.0), a, .15, .012, f"Bow longeron, {nm}")
    for i, x in enumerate(X):
        if i in (0, 6): continue                                       # the end spheres hang from their trunks, so they can leave
        for sx in (1, -1):
            u = x + sx*1.05; k.add("IfcMember", f"Sphere hoop S{i+1}", k.rev([(2.817, -.06), (2.877, -.06), (2.877, .06), (2.817, .06)], (u, 0, 0), ex), "keel", "Rubber-faced. " + ("Fixed: this sphere sets the position of the rest" if i == 3 else f"Feet slide {moves()['slide_mm'][i]:.0f} mm on a full dive"), Material="Ti-6Al-4V")
            for sy in (1, -1): k.add("IfcMember", f"Hoop foot S{i+1}", k.tube((u, sy*1.99, -2.05), (u, sy*3.2, -2.86), .075, .012), "keel", "Welded to the keel" if i == 3 else "On a slide at the keel", Material="Ti-6Al-4V")
    fx = naval.FOAM_X
    for j, s in enumerate((fx-14.2, fx-4.6, fx+5.0)):
        for e in (2.2, 7.4): k.add("IfcMember", "Foam strap", k.rev([(4.715, -.10), (4.73, -.10), (4.73, .10), (4.715, .10)], ((s+e), 0, 0), ex, 100, P(40, 1.)), "keel", "Holds the buoyancy foam down", Material="Ti-6Al-4V")
    for sx in (1, -1):
        for e in (.8, -.8):
            u = sx*6.6 + e; k.add("IfcMember", "Rack hanger, " + ("forward" if sx > 0 else "aft"), [k.tube((u, -1.05, -4.16), (u, 1.05, -4.16), .05)] + [k.tube((u, q*1.0, -4.16), (u, q*3.18, -3.2), .05) for q in (1, -1)], "keel", "Carries the drop magnets", Material="Ti-6Al-4V")
    for u in (17.80, 19.20): k.add("IfcMember", "Rack hanger, bow", [k.tube((u, -3.2, -2.37), (u, 3.2, -2.37), .07)] + [k.tube((u, q*3.2, -2.37), (u, q*3.2, -2.68), .05) for q in (1, -1)], "keel", "Carries the drop magnets", Material="Ti-6Al-4V")
    for u in (-27.1, -28.9): y = (hull_r(u) - .225)*math.cos(math.radians(33)); k.add("IfcMember", "Rack hanger, stern", k.tube((u, -y, -1.84), (u, y, -1.84), .06), "keel", "Carries the drop magnets", Material="Ti-6Al-4V")
    s = math.sqrt
    for i, x in enumerate(X):
        own = f"S{i+1}"; c = np.array((x, 0, 0.)); ledges(k, own, c, ri, slab_r, -1.08); f, w, cl = ROOM[own].split(); T = LINING["t"]; ports = [((1, 0, 0), .6)]*(i > 0) + [((-1, 0, 0), .6)]*(i < 6) + [(v, .36) for v in view if i == 0]
        if own == "S7": curtain(k, own, c, [V for V in washroom(k, x, 0, 3.) if len(V)], -1.0)
        line(k, own, c, ri, w, -.985, 1.55, ports, "wall lining"); line(k, own, c, ri, cl, 1.56, ri, ports, "ceiling"); line(k, own, c, ri, "I1", -ri, -1.19, ports + [((0, 0, -1), .6)]*(i == 3), "insulation", "Under the deck plates; foil faces inward to keep cabin air off the cold hull")
        floor(k, own, c, slab_r, -1.0, f, holes[i], [k.ext(k.circ(.57), (x, 0, -1.3), (0, 0, 1), .6)] if i == 3 else [])
def washroom(k, x, y, r, z=None):
    from .model import as_mesh
    for name, tag, q in k.log:
        if re.search(r"(toilet|shower)$", name):
            V = as_mesh(q)[1]; m = V.mean(0)
            if math.hypot(m[0]-x, m[1]-y) < r + 1 and (z is None or z[0] < m[2] < z[1]): yield V
# ---------- station ----------
def station(k, C, D, mods, stor, holes, ports, Z, dock_ports, phases):
    s1, s2 = stor; up = np.array((0, 0, 1.)); k.storey = None
    for i, c in enumerate(C):
        n = mods[i][0]; k.phase = phases[i]; ri = 4.0
        for lv, z, st in (("A", -.85, s2), ("B", -3.0, s1)):
            own = n + lv; k.storey = st; rd = math.sqrt(ri*ri - (z-.1)**2) - .05; code = ROOM[own].split(); ledges(k, own, c, ri, rd, z-.1, 16 if lv == "A" else 12)
            W = [V for V in washroom(k, c[0], c[1], ri, (c[2] + z - .05, c[2] + z + 2.1))]
            if W: 
                for g in groups(W, c): curtain(k, own, c, g, z)
            if lv == "A": line(k, own, c, ri, code[1], z+.015, 1.95, ports[i], "wall lining"); line(k, own, c, ri, code[2], 1.96, ri, ports[i], "ceiling")
            else: line(k, own, c, ri, code[1], z+.015, -1.06, ports[i], "wall lining"); line(k, own, c, ri, "I1", -ri, z-.20, ports[i], "insulation", "Under the deck plates; foil faces inward to keep cabin air off the cold hull")
            floor(k, own, c, rd, z, code[0], holes[(i, lv)], [k.box(c + np.array((0, -2.2, z-.2)), .82, .82, .5)] if lv == "A" else [])
    for j, c in enumerate(D):
        own = f"D{j+1}"; k.storey = s2; k.phase = 5; ri = 3.0; rd = math.sqrt(ri**2-.72)-.06; ledges(k, own, c, ri, rd, -.95); f, w, cl = ROOM[own].split()
        line(k, own, c, ri, w, -.835, 1.45, dock_ports[j], "wall lining"); line(k, own, c, ri, cl, 1.46, ri, dock_ports[j], "ceiling"); line(k, own, c, ri, "I1", -ri, -1.06, dock_ports[j], "insulation", "Under the deck plates"); floor(k, own, c, rd, -.85, f, [])
def groups(W, c):
    """Fixtures that stand side by side share a curtain."""
    A = sorted((math.atan2(V[:, 1].mean()-c[1], V[:, 0].mean()-c[0]), i) for i, V in enumerate(W)); out = [[W[A[0][1]]]]
    for (a, i), (b, j) in zip(A, A[1:]): (out[-1].append(W[j]) if b - a < .95 else out.append([W[j]]))
    if len(out) > 1 and A[0][0] + 2*math.pi - A[-1][0] < .95: out[0] = out.pop() + out[0]
    return out
