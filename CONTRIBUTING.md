# Contributing

Corrections from people who know ships, pressure vessels, subsea work or reactors are the most useful help. Open an issue and say which number, sheet or part is wrong and why. A source helps.

## Changing the design

1. Set up the project as described in [Code and rebuilding](docs/guide/12-code.md).
2. Change the source, not the output. Files in `docs/ifc`, `docs/drawings` and `docs/guide` are written by scripts, and so are `README.md` and `CAPABILITIES.md`.
3. Rebuild what your change touches.
4. Run `python -m pytest tests`, and `python tests/browser.py` if you changed the website.
5. Add a line to [CHANGELOG.md](CHANGELOG.md).

## House rules

- A new number needs a formula, a source or the word "assumed".
- New parts need a name, a material, a group and a build phase.
- If a check fails, change the design. Don't loosen the check without saying why.
- Keep new names and shapes original. No designs from films or television.
- No weapons, and nothing meant to harm animals.
