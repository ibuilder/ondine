"""Cost and funding workbook: python proforma.py  ->  docs/ondine-pro-forma.xlsx and docs/cost.json
Every number a reader may change is blue. Three cases (1 best, 2 middle, 3 worst) are worked out side by side; the year-by-year sheet follows the one chosen on Inputs."""
import json, os, subprocess, sys, shutil, tempfile
from openpyxl import Workbook, load_workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.chart import BarChart, Reference
from openpyxl.formatting.rule import CellIsRule
from openpyxl.utils import get_column_letter as L
from ondine import fabric, naval as n
OUT = "docs/ondine-pro-forma.xlsx"; Y0, NY = 2027, 30
J = "Judgment. No published price found"
S = dict(cold="https://www.globalsecurity.org/military/world/china/asq-newcon-8.htm", lab600="https://www.marineinsight.com/shipping-news/china-begins-construction-of-2000-meters-deep-sea-manned-laboratory/", va="https://www.congress.gov/crs_external_products/RL/PDF/RL32418/RL32418.295.pdf", vat="https://www.congress.gov/crs_external_products/IF/PDF/IF11826/IF11826.42.pdf",
    alvin="https://www.whoi.edu/press-room/news-release/upgraded-alvin-leaves-woods-hole", alvinw="https://whoi.edu/what-we-do/explore/underwater-vehicles/hov-alvin/history-of-alvin/alvin-upgrade/", triton="https://en.wikipedia.org/wiki/DSV_Limiting_Factor", inl="https://gain.inl.gov/content/uploads/4/2026/03/02-Hanna_MREconomics_2026-MRP-Review.pdf", ooi="https://www.whoi.edu/oceanus/feature/ocean-observatories-system-is-up-and-running/", ooiy="https://www.aip.org/fyi/the-week-of-june-22-2026",
    arf="https://nsf-gov-resources.nsf.gov/2023-03/NSF%20FY24%20CJ_Entire%20Rollup-revised.pdf", csv="https://www.marinetechnologynews.com/news/subsea-vessel-market-outlook-656979", cable="https://issuu.com/subtelforum/docs/almanac_issue_56", power="https://marketsandmarkets.com/Market-Reports/submarine-cable-system-market-184625.html", proteus="https://www.scubadiving.com/fabien-cousteau-building-135-million-underwater-space-station", day="https://marineinspection.app/article/research-vessel-inspection-oceanographic-survey-vessel-compliance")
# ---------- quantities off the models: name, value, unit, where from ----------
Q = [("ti", "Submarine pressure hull, titanium", 134.53*4.43, "t"), ("struct", "Submarine outer structure and skin", round(fabric.outer()["mass"], 0), "t"), ("foam", "Submarine buoyancy foam", 430.28*.68, "t"), ("subkwh", "Submarine batteries", 20000, "kWh"), ("subkw", "Submarine motors", n.MAIN_KW + 2*n.POD_KW, "kW"), ("subsph", "Submarine spheres", 7, "no."),
     ("dry", "Submarine dry weight", round(fabric.dry(), 0), "t"), ("hy", "Station pressure hulls, steel", 383.45*7.85, "t"), ("s355", "Station caissons, legs and braces, steel", (343.84+130.28)*7.85, "t"), ("stsph", "Station and lock spheres", 9, "no."), ("stkwh", "Station batteries", n.BATT_KWH, "kWh"), ("pods", "Escape pods", 3, "no."), ("dock", "Docking locks", 2, "no."), ("comp", "Compute vessels", 2, "no."), ("auv", "Survey vehicles", 3, "no."),
     ("react", "Reactor modules, 1,000 kW each", 2, "no."), ("days", "Offshore days to install, sheet C-101", 385, "days"), ("subcrew", "People aboard the submarine", 12, "people"), ("stcrew", "People aboard the station", 16, "people"), ("compkw", "Compute load", n.LOADS["compute"], "kW")]
# ---------- build cost: item, group, kind, phase, quantity key or number, unit, best, middle, worst ($M per unit), basis ----------
B = [("Seabed and soil survey, 4,000 m", "Station", "Direct", 0, 1, "lump", 10, 20, 40, J), ("Early design, safety case and class approval", "Shared", "Direct", 0, 1, "lump", 30, 60, 120, J),
     ("Sphere forging and welding development", "Submarine", "Direct", 1, 1, "lump", 80, 160, 350, "Judgment. Nobody makes a 6 m titanium sphere with a 180 mm wall"), ("Pressure test chamber big enough for a sphere", "Submarine", "Direct", 1, 1, "lump", 60, 120, 250, "Judgment. No existing chamber of this size and pressure was found"),
     ("Titanium pressure hull", "Submarine", "Direct", 2, "ti", "t", .25, .50, .90, J + ". Finished, machined and tested"), ("Outer structure, skin and fins", "Submarine", "Direct", 2, "struct", "t", .10, .20, .35, J), ("Buoyancy foam rated for 6,000 m", "Submarine", "Direct", 2, "foam", "t", .06, .10, .16, J), ("Pressure-tolerant batteries", "Submarine", "Direct", 2, "subkwh", "kWh", .002, .004, .008, J),
     ("Motors, pods and thrusters", "Submarine", "Direct", 2, "subkw", "kW", .010, .020, .040, J), ("Air, water, power and fire systems", "Submarine", "Direct", 2, "subsph", "sphere", 6, 11, 22, J), ("Interiors", "Submarine", "Direct", 2, "subsph", "sphere", 1, 2, 4, J), ("Sonar, navigation, arms and two remote vehicles", "Submarine", "Direct", 2, 1, "lump", 40, 70, 120, J), ("Emergency release gear", "Submarine", "Direct", 2, 1, "lump", 10, 20, 40, "Judgment. Not designed yet"),
     ("Submarine detailed design", "Submarine", "Percent", 1, None, "of direct cost", .25, .35, .50, J), ("Submarine assembly, sea trials and certification", "Submarine", "Percent", 2, None, "of direct cost", .35, .50, .70, J),
     ("Support ship", "Shared", "Direct", 2, 1, "ship", 120, 200, 350, J), ("Shore base, simulator and training", "Shared", "Direct", 2, 1, "lump", 20, 40, 80, J),
     ("Steel pressure hulls, first half", "Station", "Direct", 3, "hy/2", "t", .040, .075, .130, J), ("Steel pressure hulls, second half", "Station", "Direct", 4, "hy/2", "t", .040, .075, .130, J), ("Caissons, legs and braces", "Station", "Direct", 3, "s355", "t", .008, .014, .025, J), ("Sphere fit-out, first four", "Station", "Direct", 3, 4, "sphere", 8, 15, 30, J), ("Sphere fit-out, last five", "Station", "Direct", 4, 5, "sphere", 8, 15, 30, J),
     ("Life-support plants", "Station", "Direct", 3, 2, "plant", 25, 50, 100, J), ("Station batteries", "Station", "Direct", 3, "stkwh", "kWh", .0015, .003, .006, J), ("Docking locks and cradle", "Station", "Direct", 3, "dock", "lock", 15, 30, 60, J), ("Escape pods", "Station", "Direct", 3, "pods", "pod", 15, 25, 45, J), ("Yards, ring mains and outside plant", "Station", "Direct", 4, 1, "lump", 40, 75, 150, J), ("Cargo lander and crawler", "Station", "Direct", 3, 1, "lump", 20, 35, 60, J),
     ("Compute vessels", "Station", "Direct", 4, "comp", "vessel", 10, 18, 30, J), ("Survey vehicles and garages", "Station", "Direct", 4, "auv", "vehicle", 3, 5, 8, J), ("Surface raft and tether", "Station", "Direct", 4, 1, "lump", 8, 15, 30, J),
     ("Shore cable, power and data", "Station", "Direct", 3, "km", "km", .25, .60, 2.0, "Between two published averages: $0.075M a km for telecom cable and $2.0M to $6.8M for large power cable"),
     ("Reactor modules", "Reactors", "Direct", 4, "react", "module", 136, 250, 500, "Best case is INL's first-unit estimate for a 7 MW-thermal heat-pipe reactor on land. The rest is judgment"), ("Reactor licensing and deep-sea qualification", "Reactors", "Direct", 4, "sw", "lump", 100, 200, 400, "Judgment. No crewed seabed reactor has been licensed"),
     ("Deep lowering system for 372 t lifts", "Station", "Direct", 3, 1, "lump", 40, 80, 150, J), ("Installation fleet, first half", "Station", "Direct", 3, "days/2", "day", .50, 1.00, 2.00, "Judgment, with weather delay. Large subsea construction ships alone exceeded $0.08M a day in 2025"), ("Installation fleet, second half", "Station", "Direct", 4, "days/2", "day", .50, 1.00, 2.00, "As above"),
     ("Station detailed design and certification", "Station", "Percent", 3, None, "of direct cost", .20, .30, .45, J), ("Station assembly and dockside testing", "Station", "Percent", 4, None, "of direct cost", .15, .25, .40, J)]
# ---------- running cost a year ----------
R = [("Submarine crews, four rotations", "Submarine", "subcrew*4", "people", .20, .25, .32, J + ". Pay, benefits, travel"), ("Support ship", "Submarine", 330, "days", .06, .09, .14, "Best case is the top of the $30,000 to $60,000 a day range for global-class research ships"), ("Submarine upkeep and refits", "Submarine", "%Submarine", "of build", .02, .03, .05, J), ("Shore team", "Submarine", 80, "people", .15, .19, .25, J), ("Food, spares and supplies, submarine", "Submarine", 1, "lump", 2, 4, 7, J), ("Insurance or self-insurance", "Submarine", "%Submarine", "of build", .005, .010, .020, J),
     ("Station crews, three rotations", "Station", "stcrew*3", "people", .20, .25, .32, J), ("Supply and lander runs", "Station", 60, "ship days", .08, .15, .25, "Best case is the 2025 rate for a large subsea construction ship"), ("Station upkeep", "Station", "%Station", "of build", .015, .025, .040, J), ("Food, spares and supplies, station", "Station", 1, "lump", 3, 6, 10, J), ("Insurance or self-insurance, station", "Station", "%Station", "of build", .005, .010, .020, J), ("Money set aside to remove the station", "Station", "%Station", "of build", .005, .010, .015, J),
     ("Reactor operators, security and oversight", "Reactors", "react", "module", 8, 15, 30, J), ("Reactor removal and fuel fund", "Reactors", "react", "module", 3, 6, 12, J)]
# ---------- income a year ----------
I = [("Submarine research days sold", "Submarine", "days", 200, 150, 80, .15, .12, .09, "Judgment. A global-class ship alone runs $0.03M to $0.06M a day"), ("Filming, education and training", "Submarine", "lump", 1, 1, 1, 6, 3, 1, J), ("Visiting scientist days: 8 berths, 80%, 60% and 40% full", "Station", "person-days", 2336, 1752, 1168, .040, .025, .015, J), ("Instruments hosted for others", "Station", "slots", 60, 40, 20, .25, .15, .10, J), ("Seabed computing, 200 kW", "Station", "kW-years", 200, 200, 100, .0048, .0030, .0022, "Judgment, near ordinary data-center rent")]
PHASES = [("0  Survey and early design", 2027, 3, "Go only if the soil and the safety case hold up"), ("1  Prove the sphere", 2029, 3, "Go only if a full-size sphere passes its test"), ("2  Build and dive the submarine", 2031, 5, "Useful by itself: it can work from its ship"), ("3  First half of the station", 2035, 4, "Runs on the shore cable with four spheres and one lock"), ("4  Finish the station", 2038, 4, "Remaining spheres, yards and the reactors")]
SRC = ["Government science agencies", "Partner countries", "Defense and energy agencies", "Foundations and donors", "Industry partners"]
SHARE = [(.40, 0, .20, .40, 0), (.30, .20, .30, .10, .10), (.40, .25, .20, .10, .05), (.45, .35, .10, .05, .05), (.40, .35, .20, .02, .03)]

BLUE, GREEN = Font(name="Arial", size=10, color="0000FF"), Font(name="Arial", size=10, color="008000"); F = Font(name="Arial", size=10); BOLD = Font(name="Arial", size=10, bold=True); NAVY = PatternFill("solid", fgColor="0A2A33"); PALE = PatternFill("solid", fgColor="E6EEEF"); YEL = PatternFill("solid", fgColor="FFFF00"); TOP = Border(top=Side(style="thin")); WRAP = Alignment(wrap_text=True, vertical="center", indent=1)
M0, M1, PCT = '$#,##0;($#,##0);"-"', '$#,##0.0;($#,##0.0);"-"', '0.0%;(0.0%);"-"'
def build():
    wb = Workbook(); wb.remove(wb.active); sh = {}
    def sheet(nm, title, note, widths):
        w = sh[nm] = wb.create_sheet(nm); w.sheet_view.showGridLines = False; w["A1"] = title; w["A1"].font = Font(name="Arial", size=14, bold=True); w.sheet_properties.tabColor = "FF6A3D" if nm in ("Summary", "Inputs") else "0A2A33"; w["A2"] = note; w["A2"].font = Font(name="Arial", size=10, italic=True, color="555555")
        for i, x in enumerate(widths): w.column_dimensions[L(i+1)].width = x
        w.page_setup.orientation = "landscape"; w.page_setup.fitToWidth = 1; w.page_setup.fitToHeight = 0; w.sheet_properties.pageSetUpPr.fitToPage = True; return w
    def put(w, a, v, f=None, fmt=None, fill=None, al=None):
        c = w[a]; c.value = v; c.font = f or F
        if fmt: c.number_format = fmt
        if fill: c.fill = fill
        if al: c.alignment = al
        return c
    def head(w, r, H):
        for i, h in enumerate(H): c = w.cell(r, i+1, h); c.font = Font(name="Arial", size=10, bold=True, color="FFFFFF"); c.fill = NAVY; c.alignment = Alignment(wrap_text=True, vertical="center", indent=int(i > 0 and i == len(H)-1), horizontal="right" if any(q in str(h) for q in ("$", "Best", "Middle", "Worst", "price", "sold", "Chosen", "Quantity", "Amount", "Weight,", "Value", "Starts", "Years", "Last year", "Phase ", "Running, 10", "Total")) and i else "left")
    def total(w, r, cols):
        for c in range(1, cols+1): w.cell(r, c).font = BOLD; w.cell(r, c).border = TOP; w.cell(r, c).fill = PALE
    su = sheet("Summary", "Ondine and Benthos Station: cost and funding", "2026 dollars, in millions. A rough concept estimate, not a bid. Most unit prices are judgment because nobody has built this.", [46, 18, 18, 18, 18, 60])
    ip = sheet("Inputs", "Inputs", "Change blue numbers. Yellow cells matter most. Everything else recalculates.", [46, 14, 14, 14, 60])
    q = sheet("Quantities", "Quantities measured from the IFC models", "Weights are model volumes times density. Change them only if the design changes.", [48, 14, 12, 60])
    b = sheet("Build cost", "Build cost", "Prices in $M per unit. Best, middle and worst cases side by side.", [46, 12, 10, 8, 12, 14, 11, 11, 11, 12, 12, 12, 13, 70])
    r_ = sheet("Running cost", "Running cost a year, once each part is working", "$M a year, 2026 dollars.", [44, 12, 12, 12, 11, 11, 11, 12, 12, 12, 13, 60])
    ic = sheet("Income", "Income a year, once each part is working", "$M a year, 2026 dollars. No customer has been approached.", [54, 12, 13, 10, 10, 10, 11, 11, 11, 12, 12, 12, 13, 56])
    cf = sheet("Year by year", "Year by year, for the case chosen on Inputs", "$M, 2026 dollars unless marked.", [44] + [10]*NY + [12])
    fu = sheet("Funding", "Who might pay for each phase", "Shares are assumptions. Nobody listed here has been asked.", [34] + [16]*7)
    be = sheet("Comparisons", "How the estimate compares with real projects", "Published costs are in the dollars of their own year.", [50, 14, 14, 14, 74])
    # inputs
    head(ip, 4, ["Setting", "Value", "", "", "What it does"]); rows = [("case", "Case shown: 1 best, 2 middle, 3 worst", 2, "0", "Drives Year by year and Funding"), ("sw", "Include the two reactors: 1 yes, 0 no", 1, "0", "0 leaves one shore cable and the batteries. The station would lose its spare source"), ("km", "Shore cable length, km", 200, "#,##0", "No site is chosen, so this is assumed"), ("infl", "Price growth a year", .03, PCT, "Used only for the rows marked with inflation"), ("disc", "Discount rate, above inflation", .03, PCT, "Used only for present value"), ("half", "Station running level after phase 3", .5, PCT, "Share of full crew, supply and income")]; ref = {}
    for i, (k, a, v, fm, d) in enumerate(rows): r = 5+i; put(ip, f"A{r}", a); put(ip, f"B{r}", v, BLUE, fm, YEL); put(ip, f"E{r}", d, al=WRAP); ref[k] = f"Inputs!$B${r}"
    head(ip, 13, ["Added on top of the build items", "Best", "Middle", "Worst", "Why"])
    for r, a, v, d in ((14, "Program management, legal and permits", (.08, .12, .15), J), (15, "Contingency", (.30, .50, .80), "Judgment. Large, because most parts have never been made at this size")):
        put(ip, f"A{r}", a); put(ip, f"E{r}", d, al=WRAP)
        for c, x in zip("BCD", v): put(ip, f"{c}{r}", x, BLUE, PCT, YEL)
    head(ip, 18, ["Phase", "Starts", "Years", "Last year", "Decision at the end"])
    for i, (a, s, d, t) in enumerate(PHASES): r = 19+i; put(ip, f"A{r}", a); put(ip, f"B{r}", s, BLUE, "0", YEL); put(ip, f"C{r}", d, BLUE, "0", YEL); put(ip, f"D{r}", f"=B{r}+C{r}-1", F, "0"); put(ip, f"E{r}", t, al=WRAP)
    put(ip, "A26", "Colors: blue is an input, black is worked out here, green comes from another sheet.")
    # quantities
    head(q, 4, ["Quantity", "Amount", "Unit", "From"])
    for i, (k, a, v, u) in enumerate(Q): r = 5+i; put(q, f"A{r}", a); put(q, f"B{r}", round(v, 0), BLUE, "#,##0"); put(q, f"C{r}", u); put(q, f"D{r}", "Drawings" if k in ("days",) else "IFC models and the tested sums in this repository"); ref[k] = f"Quantities!$B${r}"
    def qty(k):
        if isinstance(k, (int, float)): return k
        for op in "/*":
            if op in k: a, z = k.split(op); return f"={ref[a]}{op}{z}"
        return f"={ref[k]}*{ref['sw']}" if k == "react" else f"={ref[k]}"
    # build
    head(b, 4, ["Item", "Group", "Kind", "Phase", "Quantity", "Unit", "Best price", "Middle price", "Worst price", "Best $M", "Middle $M", "Worst $M", "Chosen $M", "Basis"]); b0, b1 = 5, 4+len(B)
    for i, (a, g, kd, ph, k, u, *p, src) in enumerate(B):
        r = b0+i; put(b, f"A{r}", a, al=WRAP); put(b, f"B{r}", g); put(b, f"C{r}", kd); put(b, f"D{r}", ph, BLUE, "0"); put(b, f"F{r}", u); put(b, f"N{r}", src, al=WRAP)
        if k is not None: v = qty(k); put(b, f"E{r}", v, GREEN if isinstance(v, str) else BLUE, "#,##0")
        for c, x in zip("GHI", p): put(b, f"{c}{r}", x, BLUE, PCT if kd == "Percent" else '$#,##0.0000' if x < .1 else '$#,##0.00')
        for c, pc in zip("JKL", "GHI"): put(b, f"{c}{r}", f"={pc}{r}*$E{r}" if kd == "Direct" else f'={pc}{r}*SUMIFS({c}${b0}:{c}${b1},$B${b0}:$B${b1},$B{r},$C${b0}:$C${b1},"Direct")', F, M1)
        put(b, f"M{r}", f"=CHOOSE({ref['case']},J{r},K{r},L{r})", F, M1)
    t = b1+1; put(b, f"A{t}", "Items, before management and contingency"); put(b, f"A{t+1}", "Program management, legal and permits"); put(b, f"A{t+2}", "Contingency"); put(b, f"A{t+3}", "Total build cost")
    for c, ic_ in zip("JKL", "BCD"): put(b, f"{c}{t}", f"=SUM({c}{b0}:{c}{b1})", F, M0); put(b, f"{c}{t+1}", f"={c}{t}*Inputs!{ic_}14", F, M0); put(b, f"{c}{t+2}", f"=({c}{t}+{c}{t+1})*Inputs!{ic_}15", F, M0); put(b, f"{c}{t+3}", f"=SUM({c}{t}:{c}{t+2})", F, M0)
    for k in range(4): put(b, f"M{t+k}", f"=CHOOSE({ref['case']},J{t+k},K{t+k},L{t+k})", F, M0)
    total(b, t+3, 14); BT = t+3; g0 = t+6; head(b, g0-1, ["With management and contingency, by group", "", "", "", "", "", "", "", "", "Best $M", "Middle $M", "Worst $M", "Chosen $M", ""]); GR = {}
    for i, g in enumerate(("Submarine", "Station", "Reactors", "Shared")):
        r = g0+i; GR[g] = r; put(b, f"A{r}", {"Shared": "Shared: early design, support ship, shore base"}.get(g, g)); put(b, f"B{r}", g)
        for c, ic_ in zip("JKL", "BCD"): put(b, f"{c}{r}", f"=SUMIFS({c}${b0}:{c}${b1},$B${b0}:$B${b1},$B{r})*(1+Inputs!{ic_}$14)*(1+Inputs!{ic_}$15)", F, M0)
        put(b, f"M{r}", f"=CHOOSE({ref['case']},J{r},K{r},L{r})", F, M0)
    p0 = g0+7; head(b, p0-1, ["With management and contingency, by phase", "", "", "Phase", "", "", "", "", "", "Best $M", "Middle $M", "Worst $M", "Chosen $M", ""])
    for i in range(5):
        r = p0+i; put(b, f"A{r}", f"=Inputs!A{19+i}", GREEN); put(b, f"D{r}", i, F, "0")
        for c, ic_ in zip("JKL", "BCD"): put(b, f"{c}{r}", f"=SUMIFS({c}${b0}:{c}${b1},$D${b0}:$D${b1},$D{r})*(1+Inputs!{ic_}$14)*(1+Inputs!{ic_}$15)", F, M0)
        put(b, f"M{r}", f"=CHOOSE({ref['case']},J{r},K{r},L{r})", F, M0)
    # running
    head(r_, 4, ["Item", "Group", "Quantity", "Unit", "Best price", "Middle price", "Worst price", "Best $M", "Middle $M", "Worst $M", "Chosen $M", "Basis"]); r1 = 4+len(R)
    for i, (a, g, k, u, *p, src) in enumerate(R):
        r = 5+i; pc = isinstance(k, str) and k[0] == "%"; put(r_, f"A{r}", a, al=WRAP); put(r_, f"B{r}", g); put(r_, f"D{r}", u); put(r_, f"L{r}", src, al=WRAP)
        if not pc: v = qty(k); put(r_, f"C{r}", v, GREEN if isinstance(v, str) else BLUE, "#,##0")
        for c, x in zip("EFG", p): put(r_, f"{c}{r}", x, BLUE, PCT if pc else '$#,##0.00')
        for c, pr, bc in zip("HIJ", "EFG", "JKL"): put(r_, f"{c}{r}", f"={pr}{r}*'Build cost'!{bc}${GR[k[1:]]}" if pc else f"={pr}{r}*$C{r}", GREEN if pc else F, M1)
        put(r_, f"K{r}", f"=CHOOSE({ref['case']},H{r},I{r},J{r})", F, M1)
    # income
    head(ic, 4, ["Item", "Group", "Unit", "Best sold", "Middle sold", "Worst sold", "Best price", "Middle price", "Worst price", "Best $M", "Middle $M", "Worst $M", "Chosen $M", "Basis"]); i1 = 4+len(I)
    for i, (a, g, u, *v, src) in enumerate(I):
        r = 5+i; put(ic, f"A{r}", a, al=WRAP); put(ic, f"B{r}", g); put(ic, f"C{r}", u); put(ic, f"N{r}", src, al=WRAP)
        for c, x in zip("DEFGHI", v): put(ic, f"{c}{r}", x, BLUE, "#,##0" if c in "DEF" else '$#,##0.0000' if x < .01 else '$#,##0.000')
        for c, s, p in zip("JKL", "DEF", "GHI"): put(ic, f"{c}{r}", f"={s}{r}*{p}{r}", F, M1)
        put(ic, f"M{r}", f"=CHOOSE({ref['case']},J{r},K{r},L{r})", F, M1)
    def subs(w, last, cols, name, labels):
        out = {}
        for i, g in enumerate(labels): 
            r = last+1+i; out[g] = r; put(w, f"A{r}", f"{name}, {g.lower()}"); put(w, f"B{r}", g)
            for c in cols: put(w, f"{c}{r}", f"=SUMIFS({c}$5:{c}${last},$B$5:$B${last},$B{r})", F, M1)
        r = last+1+len(labels); put(w, f"A{r}", f"Total {name.lower()} a year"); out["all"] = r
        for c in cols: put(w, f"{c}{r}", f"=SUM({c}5:{c}{last})", F, M1)
        return out
    RR = subs(r_, r1, "HIJK", "Running cost", ("Submarine", "Station", "Reactors")); total(r_, RR["all"], 12); II = subs(ic, i1, "JKLM", "Income", ("Submarine", "Station")); total(ic, II["all"], 14)
    # year by year
    head(cf, 4, ["Year"] + [""]*NY + ["Total"]); lab = ["Phase 0", "Phase 1", "Phase 2", "Phase 3", "Phase 4", "Build spending", "Submarine working", "Station working", "Reactors working", "Running cost", "Income", "Outside funding needed", "Running total of funding", "With inflation: funding needed", "Present value of funding needed"]
    for i, a in enumerate(lab): put(cf, f"A{5+i}", f"=Inputs!A{19+i}" if i < 5 else a, GREEN if i < 5 else F)
    e = L(1+NY)
    for y in range(NY):
        c = L(2+y); put(cf, f"{c}4", Y0 if y == 0 else f"={L(1+y)}4+1", Font(name="Arial", size=10, bold=True, color="FFFFFF"), "0", NAVY)
        for i in range(5): put(cf, f"{c}{5+i}", f"=IF(AND({c}$4>=Inputs!$B{19+i},{c}$4<=Inputs!$D{19+i}),'Build cost'!$M{p0+i}/Inputs!$C{19+i},0)", GREEN, M0)
        put(cf, f"{c}10", f"=SUM({c}5:{c}9)", F, M0); put(cf, f"{c}11", f"=IF({c}$4>Inputs!$D$21,1,0)", F, '0%;;"-"'); put(cf, f"{c}12", f"=IF({c}$4>Inputs!$D$23,1,IF({c}$4>Inputs!$D$22,{ref['half']},0))", F, '0%;;"-"'); put(cf, f"{c}13", f"=IF({c}$4>Inputs!$D$23,1,0)", F, '0%;;"-"')
        put(cf, f"{c}14", f"={c}11*'Running cost'!$K${RR['Submarine']}+{c}12*'Running cost'!$K${RR['Station']}+{c}13*'Running cost'!$K${RR['Reactors']}", GREEN, M0); put(cf, f"{c}15", f"={c}11*Income!$M${II['Submarine']}+{c}12*Income!$M${II['Station']}", GREEN, M0)
        put(cf, f"{c}16", f"={c}10+{c}14-{c}15", F, M0); put(cf, f"{c}17", f"={c}16" if y == 0 else f"={L(1+y)}17+{c}16", F, M0); put(cf, f"{c}18", f"={c}16*(1+{ref['infl']})^({c}$4-2026)", F, M0); put(cf, f"{c}19", f"={c}16/(1+{ref['disc']})^({c}$4-2026)", F, M0)
    T_ = L(2+NY)
    for r in (5, 6, 7, 8, 9, 10, 14, 15, 16, 18, 19): put(cf, f"{T_}{r}", f"=SUM(B{r}:{e}{r})", BOLD, M0)
    total(cf, 10, 2+NY); total(cf, 16, 2+NY); cf.freeze_panes = "B5"
    ch = BarChart(); ch.type = "col"; ch.grouping = "stacked"; ch.overlap = 100; ch.title = "Spending and running cost by year, $M"; ch.height, ch.width = 9, 30
    for r, col in ((10, "E2572B"), (14, "2F86C4")): ch.add_data(Reference(cf, min_col=1, max_col=1+NY, min_row=r), from_rows=True, titles_from_data=True); ch.series[-1].graphicalProperties.solidFill = col
    ch.set_categories(Reference(cf, min_col=2, max_col=1+NY, min_row=4)); ch.roundedCorners = False; ch.legend.overlay = False; ch.legend.position = "b"; ch.title.overlay = False; ch.x_axis.delete = False; ch.y_axis.delete = False; ch.y_axis.number_format = "#,##0"; cf.add_chart(ch, "A22")
    # funding
    head(fu, 4, ["Share of each phase"] + [f"Phase {i}" for i in range(5)] + ["Running, 10 years", ""]); run10 = (.45, .30, .15, .05, .05)
    for i, a in enumerate(SRC):
        r = 5+i; put(fu, f"A{r}", a)
        for j in range(5): put(fu, f"{L(2+j)}{r}", SHARE[j][i], BLUE, PCT)
        put(fu, f"G{r}", run10[i], BLUE, PCT)
    put(fu, "A10", "Adds up to")
    for c in "BCDEFG": put(fu, f"{c}10", f"=SUM({c}5:{c}9)", F, PCT)
    total(fu, 10, 7); head(fu, 13, ["$M"] + [f"Phase {i}" for i in range(5)] + ["Running, 10 years", "Total"])
    for i, a in enumerate(SRC):
        r = 14+i; put(fu, f"A{r}", a)
        for j in range(5): c = L(2+j); put(fu, f"{c}{r}", f"={c}{5+i}*'Build cost'!$M{p0+j}", GREEN, M0)
        put(fu, f"G{r}", f"=G{5+i}*10*MAX(0,'Running cost'!$K${RR['all']}-Income!$M${II['all']})", GREEN, M0); put(fu, f"H{r}", f"=SUM(B{r}:G{r})", F, M0)
    put(fu, "A19", "Total")
    for c in "BCDEFGH": put(fu, f"{c}19", f"=SUM({c}14:{c}18)", F, M0)
    total(fu, 19, 8); put(fu, "A21", "Loans are left out on purpose. Income does not cover running cost, so there is nothing to repay them with.")
    # comparisons
    head(be, 4, ["Project", "Cost, $M", "Weight, t", "$M a tonne", "Source and note"]); C = [("China cold-seep facility: 2,000 m seabed lab, ship and network", 370, 600, S["cold"] + "  Weight is the lab alone: " + S["lab600"]), ("US Navy Virginia-class submarine, each", 5000, 7800, S["va"] + "  Weight is the original design: " + S["vat"]), ("Alvin rebuild, 2013, three people", 41, 16, S["alvin"] + "  35,200 lb: " + S["alvinw"])]
    for i, (a, v, w, s) in enumerate(C): r = 5+i; put(be, f"A{r}", a, al=WRAP); put(be, f"B{r}", v, BLUE, M0); put(be, f"C{r}", w, BLUE, "#,##0"); put(be, f"D{r}", f"=B{r}/C{r}", F, '$#,##0.00'); put(be, f"E{r}", s, al=WRAP)
    for r, nm, col in ((8, "best", "J"), (9, "middle", "K"), (10, "worst", "L")): put(be, f"A{r}", f"Ondine, this estimate, {nm} case"); put(be, f"B{r}", f"='Build cost'!{col}{GR['Submarine']}", GREEN, M0); put(be, f"C{r}", f"={ref['dry']}", GREEN, "#,##0"); put(be, f"D{r}", f"=B{r}/C{r}", F, '$#,##0.00'); put(be, f"E{r}", "With development, management and contingency")
    head(be, 13, ["Other yardsticks", "$M", "", "", "Source"]); O = [("Triton 36000/2, two people, full ocean depth", 37, S["triton"]), ("Proteus seabed lab, 60 ft down, with three years of running", 135, S["proteus"]), ("Ocean Observatories Initiative, build and first deployments", 386, S["ooi"]), ("Ocean Observatories Initiative, a year to run", 39, S["ooiy"]), ("US academic research fleet, NSF share a year, FY2024 request", 129.23, S["arf"]), ("INL first-unit estimate, 7 MW-thermal heat-pipe reactor", 136, S["inl"]), ("Large subsea construction ship, a day, 2025", .08, S["csv"]), ("Telecom cable, a km", .075, S["cable"]), ("Large power cable system, a km, low end", 2.0, S["power"]), ("Global-class research ship, a day, top of range", .06, S["day"])]
    for i, (a, v, s) in enumerate(O): r = 14+i; put(be, f"A{r}", a, al=WRAP); put(be, f"B{r}", v, BLUE, '$#,##0.000' if v < 1 else M0); put(be, f"E{r}", s, al=WRAP)
    # summary
    head(su, 4, ["$M, 2026 dollars", "Best", "Middle", "Worst", "Chosen case", "What it means"]); X = [("Submarine", "Build cost", GR["Submarine"], "JKLM", "Includes learning to make the spheres"), ("Station", "Build cost", GR["Station"], "JKLM", "Includes the installation ships and shore cable"), ("Reactors", "Build cost", GR["Reactors"], "JKLM", "Zero if switched off on Inputs"), ("Early design, support ship, shore base", "Build cost", GR["Shared"], "JKLM", ""), ("Total to build", "Build cost", BT, "JKLM", "With management and contingency"),
        ("Running cost a year, all working", "Running cost", RR["all"], "HIJK", "People, ships, upkeep, insurance, removal fund"), ("Income a year, all working", "Income", II["all"], "JKLM", "If customers appear at these prices")]
    for i, (a, s, rr, cc, d) in enumerate(X):
        r = 5+i; put(su, f"A{r}", a); put(su, f"F{r}", d, al=WRAP)
        for c, k in zip("BCDE", cc): put(su, f"{c}{r}", f"='{s}'!{k}{rr}", GREEN, M0)
    put(su, "A12", "Outside money needed every year"); put(su, "A13", "Share of running cost covered by income"); put(su, "F12", "Never turns a profit in any case", al=WRAP); put(su, "F13", "", al=WRAP)
    for c in "BCDE": put(su, f"{c}12", f"={c}10-{c}11", F, M0); put(su, f"{c}13", f"=IF({c}10=0,0,{c}11/{c}10)", F, PCT)
    total(su, 9, 6); total(su, 12, 6); put(su, "F12", '=IF(MIN(B12:D12)>0,"Income falls short in all three cases","Income covers running cost in at least one case")', BOLD, al=WRAP)
    head(su, 16, ["Stop after each phase, $M", "Best", "Middle", "Worst", "Chosen case", "What you would have"]); W_ = ["A site, soil data and a safety case, or a clear no", "A tested sphere, or proof it cannot be made", "A working 6,000 m research submarine and its ship", "Half a station on the shore cable", "The full design"]
    for i in range(5):
        r = 17+i; put(su, f"A{r}", f"=Inputs!A{19+i}", GREEN); put(su, f"F{r}", W_[i], al=WRAP)
        for c, k in zip("BCDE", "JKLM"): put(su, f"{c}{r}", f"=SUM('Build cost'!{k}${p0}:{k}{p0+i})", GREEN, M0)
    head(su, 24, ["Chosen case over 30 years", "$M", "", "", "", ""]); 
    for r, a, k in ((25, "Outside funding needed, 2026 dollars", 16), (26, "Same, with inflation", 18), (27, "Same, present value", 19)): put(su, f"A{r}", a); put(su, f"B{r}", f"='Year by year'!{T_}{k}", GREEN, M0)
    head(su, 30, ["Checks", "Should be zero", "", "", "", ""])
    for r, a, k in ((31, "Phases add up to the total", f"=ROUND(SUM('Build cost'!M{p0}:M{p0+4})-'Build cost'!M{BT},4)"), (32, "Groups add up to the total", f"=ROUND(SUM('Build cost'!M{g0}:M{g0+3})-'Build cost'!M{BT},4)"), (33, "Year by year spends the whole total", f"=ROUND('Year by year'!{T_}10-'Build cost'!M{BT},4)"), (34, "Funding shares add up to 100%", "=ROUND(SUM(Funding!B10:G10)-6,6)"), (35, "Money raised equals build cost", f"=ROUND(SUM(Funding!B19:F19)-'Build cost'!M{BT},4)")): put(su, f"A{r}", a); put(su, f"B{r}", k, GREEN, '0.00;(0.00);"OK"')
    for w, c in ((b, "B5"), (r_, "B5"), (ic, "B5")): w.freeze_panes = c
    wb.save(OUT); return dict(BT=BT, GR=GR, p0=p0, RR=RR, II=II)
def export(m):
    w = load_workbook(OUT, data_only=True); b, r, i, y, s = (w[k] for k in ("Build cost", "Running cost", "Income", "Year by year", "Summary")); g = lambda s_, a: round(s_[a].value, 1); D = dict(cases=["Best", "Middle", "Worst"])
    D["total"] = [g(b, f"{c}{m['BT']}") for c in "JKL"]; D["groups"] = {k: [g(b, f"{c}{v}") for c in "JKL"] for k, v in m["GR"].items()}; D["phases"] = [dict(name=PHASES[q][0][3:], start=PHASES[q][1], years=PHASES[q][2], cost=[g(b, f"{c}{m['p0']+q}") for c in "JKL"], gate=PHASES[q][3]) for q in range(5)]
    D["running"] = [g(r, f"{c}{m['RR']['all']}") for c in "HIJ"]; D["income"] = [g(i, f"{c}{m['II']['all']}") for c in "JKL"]
    D["top"] = sorted([[B[q][0], g(b, f"K{5+q}")] for q in range(len(B))], key=lambda a: -a[1])[:8]; D["runitems"] = sorted([[R[q][0], g(r, f"I{5+q}")] for q in range(len(R))], key=lambda a: -a[1]); D["incitems"] = sorted([[I[q][0], g(i, f"K{5+q}")] for q in range(len(I))], key=lambda a: -a[1])
    D["years"] = [[y.cell(4, 2+q).value, g(y, f"{L(2+q)}10"), g(y, f"{L(2+q)}14"), g(y, f"{L(2+q)}15")] for q in range(NY)]; D["thirty"] = [g(s, "B25"), g(s, "B26"), g(s, "B27")]; D["pertonne"] = [round(w["Comparisons"][f"D{q}"].value, 2) for q in (5, 6, 7, 8, 9, 10)]
    json.dump(D, open("docs/cost.json", "w"), indent=1); return D
if __name__ == "__main__":
    m = build()                                                     # LibreOffice then works out every formula so viewers show numbers
    if len(sys.argv) > 1: print(subprocess.run([sys.executable, sys.argv[1], OUT, "120"], capture_output=True, text=True).stdout)
    else:
        with tempfile.TemporaryDirectory() as t: subprocess.run(["soffice", "--headless", "--convert-to", "xlsx", "--outdir", t, OUT], check=True, capture_output=True); shutil.copy(os.path.join(t, os.path.basename(OUT)), OUT)
    D = export(m); print("build", D["total"], "run", D["running"], "income", D["income"])
