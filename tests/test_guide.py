"""The guide, README and CAPABILITIES must match the code, and their links must work."""
import os, re, pytest
from tools import guide
OUT = guide.make()
@pytest.mark.parametrize("p", sorted(OUT))
def test_current(p): assert open(p).read() == OUT[p], "run python tools/guide.py"
@pytest.mark.parametrize("p", [p for p in sorted(OUT) if p.endswith(".md")] + ["CONTRIBUTING.md", "CHANGELOG.md"])
def test_links(p):
    t = open(p).read(); assert "{{" not in t
    for u in re.findall(r"\]\(([^)#]+)\)", t):
        if not u.startswith("http"): assert os.path.exists(os.path.join(os.path.dirname(p), u)), u
def test_every_sheet_described(): assert set(guide.SHEETS) == {s["no"] for s in __import__("json").load(open("docs/drawings/index.json"))}
def test_ids_shared():
    ids = lambda k: {e.GlobalId for e in guide.ifc(k).by_type("IfcElement")}
    assert ids("ondine-submarine") | ids("benthos-station") == ids("station-with-submarine-docked") and ids("ondine-systems") <= ids("ondine-submarine") and ids("benthos-systems") <= ids("benthos-station")
