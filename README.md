# rik-sapling-test

Sapling drills (see `TASKS.md`) plus two scratch projects to practise in:

- `rust-playground/` — one Cargo crate, one binary per experiment
  (see `rust-playground/README.md`)
- `python-playground/` — one `uv` project, one script per experiment
  (see `python-playground/README.md`)

Both projects also build with Buck2 from the repo root:
`buck2 build //...` (see `BUCK2.md`). Cargo and `uv` still work
unchanged.

The loose `greet.py` / `test_greet.py` at the root stay as the original
Sapling drill fixture.
