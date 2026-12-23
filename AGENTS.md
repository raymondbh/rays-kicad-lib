# Working on Ray's KiCad library

Keep project files, symbol fields, comments, and commit messages in English.

## Adding or changing components

- Read [the symbol conventions](docs/SYMBOL_CONVENTIONS.md) before editing
  `Description`, `ki_keywords`, or `Datasheet`. Check ratings, package, and
  pin order against the exact manufacturer's variant. When a family needs a
  new description format, document it and update the validator and tests.
- For entries in `tools/bjt_catalog.json`, edit the catalog and run
  `python tools/generate_bjt_symbols.py`. See [BJT arrays](docs/BJT_ARRAYS.md).
- Keep [the component catalog](docs/COMPONENTS.md) and its counts in sync.
  Update `EXPECTED_SYMBOLS` in `tools/validate_library.py` when the count changes.
- Every distributed symbol needs a bundled ngspice model, explicit pin
  mapping, and a suitable footprint where applicable. Record model sources
  and limitations in [MODEL_SOURCES.md](MODEL_SOURCES.md).

## Verification

Run `python tools/validate_library.py` and `git diff --check`. Run
`python -m unittest discover -s tests` when changing description checks.
For model or pin changes, follow the simulation and export checks in
[PCM packaging](docs/PCM_PACKAGING.md). Keep metadata edits separate from
electrical changes and leave version and index updates for release preparation.
