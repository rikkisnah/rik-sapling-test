# rust-playground

Scratch space for learning Rust inside this Sapling repo, so practice code
and Sapling practice happen together: write a little Rust, check it in as
one draft commit, repeat. No equivalent `~/src/playground` exists yet, so
this follows that idea rather than copying an existing layout.

## Layout

```text
rust-playground/
├── Cargo.toml          one crate; add a dependency here when an idea needs one
├── src/
│   ├── lib.rs          shared helpers (greet, ported from ../greet.py) + unit tests
│   ├── main.rs         the default binary: cargo run -- Rik
│   └── bin/
│       └── _template.rs  copy this to start each new experiment
└── examples/
    └── hello.rs        cargo run --example hello
```

## Adding an experiment

One file, one binary, one commit — each experiment becomes a Sapling drill:

```bash
cd rust-playground
cp src/bin/_template.rs src/bin/ownership.rs   # name it after the concept
$EDITOR src/bin/ownership.rs
cargo run --bin ownership                      # does it run?
cargo test                                     # do the lib tests still pass?

# Check it in from the repo root (normal terminal; `sl` needs no approval there)
cd ..
sl add rust-playground/src/bin/ownership.rs    # new files only; tracked files need no add
sl commit -m "rust-playground: ownership experiment"
sl                                             # see your new draft commit on the stack
```

Shared code goes in `src/lib.rs` (import it as `rust_playground::...`);
scratch that uses the library can also live as an `examples/*.rs`.
Fixing your latest experiment later is just `sl amend`.

## Everyday commands

```bash
cargo run                      # Hello, world!
cargo run -- Rik               # Hello, Rik!
cargo run --bin _template
cargo run --example hello
cargo test
cargo clippy -- -W clippy::pedantic   # optional, when you want more checks
cargo fmt
```

`target/` is ignored (see repo `.gitignore`), so builds never get checked in.

## Buck2

From the repo root, the same code also builds with Buck2:

```bash
buck2 build //rust-playground/...
buck2 run //rust-playground:main
buck2 run //rust-playground:hello
buck2 test //rust-playground:lib-test
```

A new `src/bin/<name>.rs` also needs a matching `rust_binary` in
`BUCK`. See `../BUCK2.md`.
