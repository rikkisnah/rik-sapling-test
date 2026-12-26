# TASKS.md — Sapling drills (documented for self-paced practice)

Status key: "Demonstrated (setup, 2026-12-26)" means Muse ran it while
setting this repo up. It does NOT mean practiced. Practice happens later,
on Rik's schedule; each drill has a practice log to fill in.

## How to practice (read once)

1. Open this file in your editor first. Moving `@` below the commit that
   added a file removes that file from disk, so keep the guide open, or
   recover text anytime with `sl cat -r learning-base TASKS.md`.
2. Start with `sl` and `sl status`. `@`/`.` is your working-copy parent.
   `<hash>` in drills means: copy the short hash from smartlog.
3. Practice on a parallel "(practice)" stack (see Drill 1, Option B) so
   the setup stack stays intact as a reference. Record the setup top
   hash before you start; return with `sl goto <setup-top-hash>`.
4. Safety net, in order: `sl rebase --abort` (mid-rebase only),
   `sl undo` (step back one operation, repeatable), `sl redo`,
   `sl hide <hash>` / `sl unhide <hash>` (park/restore whole commits).
5. Never amend/rebase `public` commits (`remote/main`). Confirm before
   any push. After practicing, fill the drill's practice log.

Docs: https://sapling-scm.com/docs/introduction/ ·
Cheat sheet: https://sapling-scm.com/docs/introduction/git-cheat-sheet ·
Truth per command: `sl help <command>` · Translate Git: `sl githelp -- git ...`

## Repo layout after setup

```text
Add tests for greet()              <- setup stack top
Add CLI entry point to greet.py
Add greet() helper
Add learning memory, context...    <- bookmark: learning-base (these 3 .md files)
remote/main                        <- public base, immutable
```

The docs sit at the BOTTOM on purpose: every drill commit above
`learning-base` still contains MEMORY.md / CONTEXT.md / TASKS.md.
Hash example below is from the 2026-12-26 setup demo; yours will differ.

## Drill 1 — Build a stack: no branch, no index

Status: [ ] Documented. Demonstrated (setup) 2026-12-26. Not yet practiced.
Docs first: "Creating your first commit" in
https://sapling-scm.com/docs/introduction/getting-started

### Goal
Commit without a staging area and without creating a branch, and read
the smartlog. Git equivalent: branch + `git add` + `git commit` x3.

### Option A — inspect the existing setup stack (read-only, 5 min)
```bash
sl                 # find: learning-base, 3 greet commits, remote/main
sl prev            # @ moves one commit down (repeat; then sl next back up)
sl show            # diff of the @ commit
sl log -r "draft() + remote/main" -T "{node|short} {phase} {desc|firstline}\n"
```
Expect: `draft` for all local commits, `public` only for `remote/main`.

### Option B — build your own practice stack (do this one)
```bash
sl                       # 1. note the setup-top hash for returning later
sl goto learning-base    # 2. start from docs commit (md files stay on disk)
cat > greet.py <<'PY'    # 3. first file
def greet(name: str) -> str:
    return f"Hello, {name}!"
PY
sl status                # expect: ? greet.py        (? = untracked)
sl add greet.py          # mark tracked (this is NOT staging; no index)
sl status                # expect: A greet.py
sl commit -m "Add greet() helper (practice)"
sl                       # expect: your commit on learning-base
cat > greet.py <<'PY'    # 4. second change: add CLI
def greet(name: str) -> str:
    return f"Hello, {name}!"


if __name__ == "__main__":
    import sys

    print(greet(sys.argv[1] if len(sys.argv) > 1 else "world"))
PY
sl status                # expect: M greet.py (no staged/unstaged split)
sl diff                  # the whole pending change
sl commit -m "Add CLI entry point to greet.py (practice)"   # no sl add needed
cat > test_greet.py <<'PY'   # 5. tests commit
import unittest

from greet import greet


class TestGreet(unittest.TestCase):
    def test_greets_by_name(self):
        self.assertEqual(greet("Rik"), "Hello, Rik!")


if __name__ == "__main__":
    unittest.main()
PY
sl add test_greet.py && sl commit -m "Add tests for greet() (practice)"
```

### Verify
```bash
sl                            # 3 "(practice)" commits above learning-base
python3 -m unittest -v        # expect: Ran 1 test ... OK
python3 greet.py Rik          # expect: Hello, Rik!
```
Setup-demo result (example hashes): `576153b469 -> d608f2d7b5 -> 9302ad9062`
were created exactly this way, before Drill 2 rewrote them.

### Clean up / repeat
- Keep the practice stack for Drill 2 (recommended), or park it:
  note its bottom hash, `sl goto <setup-top-hash>`, then
  `sl hide <practice-bottom-hash>` (restore later: `sl unhide <hash>`).
- Mistake at any point: `sl undo` steps back one operation at a time.

### Practice log — Date: ____  Result: ____  Notes: ____

## Drill 2 — Amend the bottom commit and restack

Status: [ ] Documented. Demonstrated (setup) 2026-12-26. Not yet practiced.
Read first: `sl help amend`, `sl help restack` (alias of `rebase --restack`).

### Goal
The core Meta review loop: a reviewer asks for a change in your bottom
diff; you fix it and restack everything above. Git equivalent: checkout
the bottom commit, `commit --amend`, then manually rebase the rest.

### Setup
Use your Drill 1 practice stack (or inspect the setup stack read-only
first). Record the three hashes: `sl log -r "draft()" -T "{node|short} {desc|firstline}\n"`.

### Steps
```bash
sl prev                  # 1. down to "Add CLI..." (test file disappears)
sl prev                  # 2. down to "Add greet() helper" (bottom)
ls; cat greet.py         # expect: v1 only (2 lines, no CLI, no test file)
cat > greet.py <<'PY'    # 3. the review fix: docstring + strip + default
def greet(name: str) -> str:
    """Return a friendly greeting, defaulting to 'world'."""
    return f"Hello, {name.strip() or 'world'}!"
PY
sl amend                 # 4. rewrite THIS commit; descendants should restack
sl                       # 5. read carefully: which outcome (A/B) did you get?
```

### Outcome A — clean auto-restack
You see lines like `restacking children automatically` and new hashes
for all three commits, same messages and order. Skip to Verify.

### Outcome B — Sapling declines (this is what setup hit)
Because the amended lines sit next to lines commit 2 added, Sapling
predicted a conflict and refused to guess. Setup-demo evidence verbatim:
```text
576153b4699a -> 794bb9adccf3 "Add greet() helper"
restacking would create conflicts (hit merge conflicts in greet.py),
so you must run it manually
```
Smartlog then shows the old commit as `x` (obsolete, `[Amended as ...]`)
with the old stack still on it, plus your new commit on its own. Nothing
is lost. Continue manually:
```bash
sl restack               # rebase children; expect conflict stop in greet.py
cat greet.py             # <<<<<<< dest (new helper) vs >>>>>>> source (CLI)
cat > greet.py <<'PY'    # write the merged file: new helper + CLI block
def greet(name: str) -> str:
    """Return a friendly greeting, defaulting to 'world'."""
    return f"Hello, {name.strip() or 'world'}!"


if __name__ == "__main__":
    import sys

    print(greet(sys.argv[1] if len(sys.argv) > 1 else "world"))
PY
sl resolve --mark greet.py
sl rebase --continue     # or bail out entirely: sl rebase --abort
```
Setup-demo result: `d608f2d7b582 -> ff673b7610cb`,
`9302ad906278 -> a2e7e4308386`; old commits became hidden/obsolete.

### Verify
```bash
sl next; sl next         # back to the top commit
sl                       # one linear stack, all-new hashes since Setup
python3 -m unittest -v   # expect: OK
python3 greet.py "   "   # expect: Hello, world! (proves the amend is in)
```

### Concepts to lock in
- Amend creates a successor commit; the old one is obsolete (`x`), not
  deleted history. That tracking is what makes undo reliable.
- "Restack" = rebase descendants onto the rewritten commit. Sapling
  does it automatically only when it predicts no conflict.

### Clean up / repeat
- Return to the reference stack: `sl goto <setup-top-hash>` and
  optionally `sl hide <practice-bottom-hash>` (`sl unhide` to restore).
- To re-run from the pre-amend state: repeat `sl undo`, checking `sl`
  after each step, until the recorded Drill 1 hashes reappear. Undo is
  per-operation (amend, restack, continue are separate steps).

### Practice log — Date: ____  Outcome (A/B): ____  Notes: ____

## Drill 3 — Safety net: undo and redo

Status: [ ] Documented. NOT demonstrated in setup. Not yet practiced.
Read first: `sl help undo` and `sl help redo` (run them; do not skip).

### Goal
Prove that history editing is reversible, one operation at a time, with
hashes restored exactly. Git comparison: `git reflog` rescue, except undo
is a first-class, guided operation instead of manual archaeology.

### Setup — record an exact baseline (do not skip; this is the test)
```bash
sl                                        # where is @?
sl whereami                               # expect: full hash of @
sl log -r "draft()" -T "{node|short} {desc|firstline}\n"   # copy this output down
```

### Part 1 — undo a pure navigation move
```bash
sl goto learning-base    # @ moves to the docs commit
sl                       # confirm @ moved and greet files left the disk
sl undo                  # read what it says it will undo BEFORE confirming
sl                       # expect: @ back at baseline; whereami matches baseline
sl redo                  # @ moves to learning-base again
sl undo                  # settle back at baseline
```

### Part 2 — undo/redo a real commit (throwaway, on a practice stack)
Stay at your practice-stack top (Drills 1-2), not the setup stack.
```bash
echo "scratch" > scratch.txt
sl add scratch.txt && sl commit -m "Scratch (undo drill)"
sl                       # note the scratch commit hash; call it S
sl undo                  # undo the commit operation
sl; sl status            # check: S gone from smartlog? what does status say
                         # about scratch.txt? (RECORD the actual behavior)
sl redo
sl                       # key check: is the redone commit hash still S?
```

### Part 3 — clean finish via hide/unhide
```bash
sl hide <S>              # park the scratch commit (observe where @ lands)
sl                       # expect: back to baseline stack shape
sl unhide <S>            # prove hide is not deletion
sl hide <S>              # park it for good; undo would also restore it
sl status                # if scratch.txt lingers uncommitted:
                         # sl forget scratch.txt, then rm scratch.txt
```

### Verify (all must be true)
- [ ] After Part 1, `sl whereami` equals the baseline hash exactly.
- [ ] In Part 2, the redone commit hash equals S (undo/redo restore
      operations, they do not create new "equivalent" commits).
- [ ] After Part 3, the `draft()` log from Setup matches your baseline
      copy line-for-line (apart from docs-commit hash if amended since).
- [ ] `python3 -m unittest -v` at the stack top still prints OK.

### If reality differs from this page
Write what actually happened (especially `sl status` for scratch.txt
after undo in Part 2, and any confirmation prompts) into MEMORY.md under
"Verified gotchas", with the date. Observed behavior beats this doc —
update this doc in the same session so it stays true.

### Concepts to lock in
- Undo steps through operations (goto, add/commit, amend, rebase, hide),
  not just commits. Multiple undos walk further back; redo walks forward.
- Obsolete/hidden commits still exist and are addressable by hash,
  which is why `unhide <hash>` works. Record hashes before hiding.

### Practice log — Date: ____  Baseline matched (Y/N): ____  Surprises: ____

## Later drills (documented briefly; expand when setup reaches them)

- Drill 4 [ ] Partial work: make 2 unrelated edits; `sl commit -i`,
  then `sl amend -i` the remainder. Git: `git add -p` without an index.
- Drill 5 [ ] `sl absorb`: edit lines from two different commits while
  at the top; absorb files each fix into its origin commit.
  Read `sl help absorb` first. Reset: `sl undo`.
- Drill 6 [ ] `sl split`: break the tests commit into two reviewable
  commits in your own terminal. Read `sl help split` first.
- Drill 7 [ ] `sl fold --from .^`: from a "scratch" commit, fold it into
  its parent (verified semantics in `sl help fold`). Git: squash.
- Drill 8 [ ] `sl metaedit` / `sl histedit <bottom-hash>`: batch-edit
  messages and reorder. Git: `rebase -i` reword/reorder, but undoable.
- Drill 9 [ ] Rebase onto a moved base (simulated): second stack off
  `remote/main` as fake upstream, then
  `sl rebase -s <greet-bottom> -d <upstream>`. Git: `pull --rebase`.
- Drill 10 [ ] Park work three ways: `sl shelve`/`unshelve`,
  `sl uncommit`, `sl hide`/`unhide`. Compare `sl status` after each.
- Drill 11 [ ] Bookmarks + GitHub push (confirm before pushing):
  `sl bookmark`, `sl help push`, `sl help pr`,
  `sl push --to <bookmark>`. Bookmarks move with rewritten commits.
  Note: this is the GitHub edge, not Meta-internal landing.
- Drill 12 [ ] Revsets (read-only, verified in setup):
  `sl log -r "stack()"`, `sl log -r "draft() % remote/main"`,
  `sl log -r ".^"`, plus `-T "{node|short} {phase} {desc|firstline}\n"`.
  Read `sl help revset`. Git: `HEAD`->`.`, `Y..X`->`X % Y`.

## Stretch (read only; cannot be practiced faithfully in this repo)

EdenFS/virtual checkouts, lazy fetch, and Meta-internal diff submission
and landing. Start: https://sapling-scm.com/docs/introduction/ and its
"Working at scale" category; learn internal submission from Meta docs.

## Setup log

- 2026-12-26 (setup only, no practice yet): Drills 1-2 demonstrated;
  Drill 3 documented from `sl help undo/redo/hide/unhide` without being
  run end-to-end (Part 2 file-status behavior to confirm on practice);
  Drills 4-12 outlined; every named command verified to exist locally
  (`strip`/`evolve`/`prune` absent in this build; use `hide`).
