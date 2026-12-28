# BUCK2.md — using Buck2 in this repo

Buck2 is Meta's build system. This repo now has one Buck2 project at the
repo root (`.buckroot`), so `rust-playground/` and `python-playground/`
build together the way directories do in a monorepo. Cargo and `uv`
still work exactly as before; Buck2 is a second way to build the same
sources, not a replacement.

Installed (2026-12-28) with Meta's installer, which puts the binary in
`~/.local/bin` (already on your `PATH`):

```bash
curl -fsSL https://raw.githubusercontent.com/facebook/buck2/main/install.sh | sh
buck2 --version   # buck2 2026-12-28-af852fae31b13113cf55648be4b49e6d9ae690d0
```

## The few ideas to learn first

- A **target** is one named thing Buck2 can build, addressed as
  `//directory:name`. The leading `//` starts at the repo root; a
  leading `:` means "a target in this same `BUCK` file".
- A **BUCK file** declares targets in its directory. Ours live in
  `rust-playground/BUCK` and `python-playground/BUCK`.
- `.buckconfig` defines **cells** (named roots such as `root`,
  `prelude`, and `toolchains`). `toolchains/BUCK` selects the bundled
  `system_demo_toolchains`, so Buck2 uses your installed Rust compiler
  and a downloaded CPython instead of a vendored prelude.
- `buck-out/` is generated output. It is ignored by Sapling; never
  commit it. `buck2 kill` stops the background daemon (`buckd`), and
  `buck2 clean` removes build output.

## Targets in this repo

```text
root//rust-playground:rust_playground   rust_library  -> src/lib.rs (greet)
root//rust-playground:main              rust_binary   -> src/main.rs
root//rust-playground:template          rust_binary   -> src/bin/_template.rs
root//rust-playground:hello             rust_binary   -> examples/hello.rs
root//rust-playground:lib-test          rust_test     -> unit tests in src/lib.rs

root//python-playground:python_playground  python_library -> python_playground package
root//python-playground:main               python_binary  -> python_playground.__main__
root//python-playground:template           python_binary  -> experiments/_template.py
root//python-playground:test-greet         python_test    -> tests/test_greet.py
```

## Command sequence to memorize

Run everything from the repo root:

```bash
buck2 targets //rust-playground/... //python-playground/...  # what can I build?
buck2 build //...                                            # build everything
buck2 run //rust-playground:main                             # run one Rust binary
buck2 run //rust-playground:hello
buck2 run //python-playground:main -- Rik                    # --, then program args
buck2 test //rust-playground:lib-test //python-playground:test-greet
```

The loop to practise is the same shape as Cargo's:
**targets → build → run → test**. `//...` means every target under the
root; `//rust-playground/...` narrows it to one subtree.

## Adding a new experiment

Buck2 build files are explicit, so a new source file also needs a new
target (this is the main difference from Cargo's `src/bin/`
convention and from running a script directly with `uv run`).

Rust — copy the `template` target in `rust-playground/BUCK`:

```python
rust_binary(
    name = "ownership",
    srcs = ["src/bin/ownership.rs"],
    crate_root = "src/bin/ownership.rs",
    edition = "2021",
    deps = [":rust_playground"],   # only if it uses greet()/the library
)
```

then `buck2 run //rust-playground:ownership`.

Python — copy the `template` target in `python-playground/BUCK`:

```python
python_binary(
    name = "dataclasses",
    main = "experiments/dataclasses.py",
    deps = [":python_playground"],   # only if it imports python_playground
)
```

then `buck2 run //python-playground:dataclasses`.

## Check in

One commit per experiment, as usual. Include the `BUCK` edit:

```bash
sl add rust-playground/src/bin/ownership.rs   # new source files only
sl commit -m "rust-playground: ownership experiment (+ Buck target)"
```

Docs: https://buck2.build/docs/getting_started/ ·
Rules reference: https://buck2.build/docs/prelude/rules/
