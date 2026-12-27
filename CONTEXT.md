# CONTEXT.md — current state of this learning repo

Purpose: a snapshot that lets any future session (human or agent) resume
exactly where things stopped. Durable lessons go to MEMORY.md;
exercises go to TASKS.md. Update "Phase" and "Snapshot" as they change.

## Phase (2026-12-26)

- SETUP is the current phase. Practice has NOT started.
- Drills 1-2 were demonstrated by Muse during setup; Drill 3 is
  documented but was not run end-to-end. Nothing counts as practiced
  until the practice logs in TASKS.md are filled in.
- Next action (whenever Rik has time): practice Drill 1 Option B, then
  Drill 2, then Drill 3, following TASKS.md exactly and logging results.

## Repository identity (verified 2026-12-26)

- Path: `/Users/rkisnah/src/rikkisnah/rik-sapling-test`
- Remote: `ssh://git@github.com/rikkisnah/rik-sapling-test.git`
- Backend: Sapling with a Git backing store (`.sl/store/git`; no `.git`
  directory). Always use `sl`, not `git`.
- Sapling version: `0.2.20261103-145137`
- Identity: `Rik Kisnah <rikesh@gmail.com>`
- Public base: `remote/main` = `adbade103e49` ("Initial commit")

## Snapshot: structure (run `sl` for live hashes)

```text
Add tests for greet()                 draft   <- setup stack top, @ here
Add CLI entry point to greet.py       draft
Add greet() helper                    draft
Add learning memory, context...       draft   <- bookmark: learning-base
remote/main (adbade103e49)            public
```

Why docs are at the bottom: every commit above `learning-base` contains
MEMORY.md / CONTEXT.md / TASKS.md, so the guide stays on disk while you
practice above it. At `remote/main` the .md files are absent; use
`sl cat -r learning-base TASKS.md` to read them from there.

- Hashes deliberately live only in `sl` output / TASKS.md demo evidence,
  because amending the docs commit rewrites all descendant hashes.
- Tracked files at top: `README.md`, `greet.py`, `test_greet.py`,
  `MEMORY.md`, `CONTEXT.md`, `TASKS.md`, `.gitignore`, and
  `rust-playground/` (Cargo crate; `target/` is ignored), and
  `python-playground/` (uv project; `.venv/` is ignored).
- Nothing pushed. All drill/setup work is local draft history.
- Checks at top: `python3 -m unittest -v` -> OK;
  `python3 greet.py Rik` -> `Hello, Rik!`;
  `cargo test --manifest-path rust-playground/Cargo.toml` -> 2 passed.

## File map

| File | Role |
| --- | --- |
| `greet.py`, `test_greet.py` | Drill fixture code and tests |
| `rust-playground/` | Rust scratch crate; one experiment per `src/bin/*.rs`, checked in as its own draft commit |
| `python-playground/` | Python scratch project (uv); one experiment per `experiments/*.py`, checked in as its own draft commit |
| `saveall.sh`, `getall.sh` | Workspace `save-all`/`get-all` hooks: `sl`-based commit + pull --rebase + `push --to main` / pull --rebase |
| `MEMORY.md` | Durable lessons, profile, gotchas |
| `CONTEXT.md` | This file: resumable current-state snapshot |
| `TASKS.md` | Drill curriculum (Drills 1-3 fully documented) |

## How this repo differs from Meta (important)

- Same core model transfers: draft stacks, smartlog, amend/restack,
  absorb/split/fold, undo, revsets. Public docs state Sapling is
  developed and used at Meta, primarily on a large monorepo.
- Not present here: Meta's server/virtual filesystem (EdenFS; public
  docs say server + VFS are not yet available publicly) and internal
  diff submission/landing. Here GitHub is the remote, so publishing
  would use bookmarks + `sl push --to` / `sl pr` (Drill 11).
- Scale features can be read about but not faithfully practiced here.

## Working rules

1. Start with `sl` and `sl status`; know where `@` is.
2. Practice on a parallel "(practice)" stack per TASKS.md; keep the
   setup stack intact as the reference implementation.
3. Never amend/rebase `public` commits. Confirm before any push.
4. Safety net: `sl undo` / `sl redo` / `sl hide` / `sl unhide`;
   record hashes before hiding anything.
5. In Muse, expect an approval prompt for `sl` (sandbox keeps
   `.sl/` read-only). In a normal terminal, run `sl` directly.
6. After practicing a drill: fill its practice log in TASKS.md,
   promote surprises to MEMORY.md gotchas, refresh Phase above.

Docs index: https://sapling-scm.com/docs/introduction/
