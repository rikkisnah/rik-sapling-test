# python-playground

The Python counterpart to `../rust-playground/`: a proper `uv` project for
Python practice, next to the loose `../greet.py` Sapling drill fixture.
The drill fixture stays untouched at the repo root; new Python code goes here.

## Layout

```text
python-playground/
├── pyproject.toml      project metadata (hatchling, src layout, no deps yet)
├── src/
│   └── python_playground/
│       ├── __init__.py   shared helpers (greet, as in ../greet.py)
│       └── __main__.py   uv run python -m python_playground Rik
├── experiments/
│   └── _template.py      copy this to start each new experiment
└── tests/
    └── test_greet.py     uv run python -m unittest discover -s tests -v
```

## Setup and everyday commands

`uv` manages a project-local `.venv` inside this directory (ignored by
Sapling); you never need to activate it because `uv run` uses it:

```bash
cd python-playground
uv run python -m python_playground Rik        # Hello, Rik!
uv run python -m unittest discover -s tests -v
uv run python experiments/_template.py
uv add <package>                              # when an experiment needs a dep
```

Using it as a library, from the same environment:

```python
from python_playground import greet

print(greet("Rik"))  # Hello, Rik!
```

## Adding an experiment

One file, one commit — each experiment becomes a Sapling drill:

```bash
cd python-playground
cp experiments/_template.py experiments/dataclasses.py
$EDITOR experiments/dataclasses.py
uv run python experiments/dataclasses.py
uv run python -m unittest discover -s tests -v

# Check it in from the repo root (normal terminal)
cd ..
sl add python-playground/experiments/dataclasses.py   # new files only
sl commit -m "python-playground: dataclasses experiment"
sl                                                    # see the new draft commit
```

Shared code goes in `src/python_playground/`; fixing your latest
experiment later is just `sl amend`.

## Buck2

From the repo root, the same code also builds with Buck2:

```bash
buck2 build //python-playground/...
buck2 run //python-playground:main -- Rik
buck2 run //python-playground:template
buck2 test //python-playground:test-greet
```

A new `experiments/<name>.py` also needs a matching `python_binary` in
`BUCK`. See `../BUCK2.md`.
