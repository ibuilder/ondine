# Cost and plan

![Costs page](../img/cost.jpg)

The [pro forma](../ondine-pro-forma.xlsx) is a live spreadsheet, and the [costs page](https://ibuilder.github.io/ondine/cost.html) shows its results. All figures are 2026 dollars.

{{T(["", "Best", "Middle", "Worst"], [["To design, build and install"] + [usd(x) for x in D["total"]], ["Running cost a year"] + [usd(x) for x in D["running"]], ["Possible income a year"] + [usd(x) for x in D["income"]], ["Still needed a year"] + [usd(a-b) for a, b in zip(D["running"], D["income"])]])}}

Income does not cover running cost in any case, so this would need public or grant money. Plan with the middle case. The other two assume everything goes right, or wrong, at once.

## One step at a time

{{T(["Phase", "Years", "Middle cost", "Total so far", "Decision at the end"], [[f"{i}. {p['name']}", f"{p['start']} to {p['start']+p['years']-1}", usd(p["cost"][1]), usd(sum(q["cost"][1] for q in D["phases"][:i+1])), p["gate"]] for i, p in enumerate(D["phases"])])}}

## What drives it

{{T(["Largest build items, middle case", "Before management and contingency"], [[a, usd(v)] for a, v in D["top"]])}}

{{T(["Income, middle case", "A year"], [[a.split(":")[0], usd(v)] for a, v in D["incitems"]])}}

## How far to trust it

- Weights and counts come from the models. Most prices are judgment, because nobody has built this.
- Contingency is 30%, 50% or 80% of the build cost.
- No site is chosen. The shore cable is assumed to be 200 km long.
- Nobody has been asked for money, and no customer has been approached.

## Using the spreadsheet

Change the yellow cells on the Inputs tab: the case, the reactor switch, cable length, dates and contingency. Blue numbers are inputs, black ones are worked out, and green ones come from another tab. The Comparisons tab links every published cost used.
