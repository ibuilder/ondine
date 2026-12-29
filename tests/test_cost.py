"""The pro forma must follow the models, add up, and match what the web page shows."""
import json, re
import pytest
from openpyxl import load_workbook
import proforma as p
from ondine import naval as n, fabric
V = load_workbook(p.OUT, data_only=True); X = load_workbook(p.OUT); D = json.load(open("docs/cost.json")); q = {k: v for k, _, v, _ in p.Q}
def cells(w): return [c for s in w for r in s.iter_rows() for c in r if c.value is not None]
def test_no_formula_errors():
    f = [c for c in cells(X) if isinstance(c.value, str) and c.value.startswith("=")]; assert len(f) > 900
    for c in f: v = V[c.parent.title][c.coordinate].value; assert v is not None and not str(v).startswith(("#", "Err")), (c.parent.title, c.coordinate)
def test_checks_are_zero():
    for r in range(31, 36): assert abs(V["Summary"][f"B{r}"].value) < 1e-6
def test_weights_match_the_sums():
    b = {i[0]: i[1] for i in n.balance()["items"]}; assert q["ti"] == pytest.approx(b["Seven titanium spheres"] + b["Trunks, collars, hatches"], rel=.05); assert q["dry"] == pytest.approx(fabric.dry(), abs=1); assert q["foam"] == pytest.approx(b["Syntactic foam"], rel=.25); assert q["subkwh"] == 20000 and q["stkwh"] == n.BATT_KWH
def test_build_total_by_hand():
    """Add the middle case up again without the spreadsheet."""
    val = dict(q, km=200, sw=1); amt = lambda k: k if isinstance(k, (int, float)) else (val[k[:-2]] / 2 if k.endswith("/2") else val[k]); direct = {}; tot = 0
    for a, g, kd, ph, k, u, lo, mid, hi, src in p.B:
        if kd == "Direct": direct[g] = direct.get(g, 0) + round(amt(k), 0 if k in q else 6) * mid
    tot = sum(direct.values()) + sum(mid * direct[g] for a, g, kd, ph, k, u, lo, mid, hi, src in p.B if kd == "Percent"); assert tot * 1.12 * 1.5 == pytest.approx(D["total"][1], rel=2e-3)
def test_page_data_matches_workbook():
    s = V["Summary"]
    for c, i in (("B", 0), ("C", 1), ("D", 2)): assert [round(s[f"{c}{r}"].value, 1) for r in (9, 10, 11)] == [D["total"][i], D["running"][i], D["income"][i]]
def test_cases_run_from_best_to_worst():
    assert D["total"] == sorted(D["total"]) and D["running"] == sorted(D["running"]) and D["income"] == sorted(D["income"], reverse=True); assert all(r > i for r, i in zip(D["running"], D["income"]))
def test_overview_quotes_the_middle_case():
    t = open("docs/index.html").read(); m = re.search(r"about \$([\d.]+) billion to build and \$(\d+) million a year to run, against perhaps \$(\d+) million", t); assert float(m[1]) == round(D["total"][1]/1000, 1) and abs(int(m[2]) - D["running"][1]) < 2 and abs(int(m[3]) - D["income"][1]) < 1
