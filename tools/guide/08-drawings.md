# Drawings

{{len(index)}} sheets at A3. Read them on the [drawings page](https://ibuilder.github.io/ondine/drawings.html) or download the [full set](../drawings/drawing-set.pdf). Plans, sections and elevations are cut from the IFC models. Diagrams and tables come from the tested sums.

Sheet numbers start with a letter: G general, O submarine, B station, S structure, A finishes, M mechanical and general services, E electrical, P plumbing, F fire, C construction.

{{T(["Sheet", "Title", "What it shows"], [[f"[{s['no']}](../drawings/{s['no']}.pdf)", s["title"], SHEETS[s["no"]]] for s in index])}}
