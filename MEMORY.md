# MEMORY.md — durable Sapling learning notes

Purpose: facts that should survive every drill reset. Update this file only
when a concept actually clicks, a gotcha is verified in this repo, or a
preference changes. Current repo state belongs in CONTEXT.md; exercises
belong in TASKS.md.

## Learner profile (verified 2026-12-26)

- Very comfortable with Git. Teach Sapling by translating from Git, not from
  first principles.
- Joining Meta as IC7. Goal is Meta-ready fluency with `sl`: stacked draft
  commits, amending under review, restacking, and recovering safely.
- Preferred mode: hands-on drills in this repo, not lecture-only.
- All drills must be re-runnable in this repo (see TASKS.md fixture/reset).
- Phase as of 2026-12-26 is SETUP, not practice. Drills 1-3 are fully
  documented for self-paced practice later. An agent demonstration
  during setup never counts as Rik having practiced or mastered it;
  practice is only proven by a filled-in practice log in TASKS.md.

## Concepts (demonstrated in setup; consolidation pending practice)

### No staging area, no mandatory branches (Drill 1, demo 2026-12-26)

- `sl add FILE` only marks a new file tracked. After that, `sl commit` and
  `sl amend` take all tracked changes. There is no index.
- Partial work uses `sl commit -i` / `sl amend -i`, or a temp commit + `fold`.
- Local bookmarks (Git branches) are optional labels. Work happens as
  anonymous draft stacks visible in the smartlog (`sl` with no args).
- `@` in smartlog / `.` in revsets = working-copy parent (roughly `HEAD`).
  `.^` = parent. `draft()` = all local mutable commits.

### Draft vs public phases (Drill 1)

- `draft` commits are freely editable (amend, rebase, split, fold, hide).
- `public` commits (e.g. `remote/main`) are immutable. At Meta, landing a
  diff roughly corresponds to turning a draft commit public.
- One draft commit here ~ one diff in a Meta stack.

### Amend, obsolescence, restack (Drill 2, 2026-12-26)

- `sl amend` on a non-top commit rewrites it and tries to restack
  descendants automatically. Old commits become obsolete (`x` in smartlog)
  rather than being orphaned silently; successor is recorded.
- Verified gotcha: if Sapling predicts a conflict it will NOT auto-restack.
  It says to run `sl restack` manually. Flow: edit file, then
  `sl resolve --mark FILE`, then `sl rebase --continue`
  (`sl rebase --abort` to bail out).
- `sl prev` / `sl next` walk down/up the current stack (alias: `previous`).

## Verified gotchas in this environment

- This build (Sapling 0.2.20261103-145137) has no `strip`, `evolve`, or
  `prune` commands. Use `sl hide` to hide commits; recover with
  `sl unhide <hash>` or `sl undo` (both verified present).
- Layout: the docs commit is the stack bottom, bookmarked
  `learning-base`, so MEMORY/CONTEXT/TASKS stay on disk in every drill
  commit above it. At `remote/main` they vanish; read them there with
  `sl cat -r learning-base TASKS.md`.
- Inside Muse, `sl` needs approved (unsandboxed) execution because the
  sandbox keeps `.sl/` read-only and Sapling needs lock files there. In a
  normal terminal `sl` just works.
- `https://sapling-scm.com/docs/` by itself 404s in tooling; the docs
  index is https://sapling-scm.com/docs/introduction/ .

## Git -> Sapling quick translation

| Git | Sapling |
| --- | --- |
| `git log` (your work) | `sl` (smartlog) |
| `git rev-parse HEAD` | `sl whereami` |
| `git add` + `git commit` | `sl add` (once) + `sl commit` |
| checkout bottom, `commit --amend`, rebase rest | `sl goto`/`prev`, `sl amend`, `sl restack` |
| `git checkout HEAD~1` | `sl prev` |
| `Y..X` | `X % Y` (revset) |
| `git push HEAD:BRANCH` | `sl push --to BRANCH` |
| translate a Git command | `sl githelp -- git ...` (alias `sl git`) |

Full table: https://sapling-scm.com/docs/introduction/git-cheat-sheet
Model differences: https://sapling-scm.com/docs/introduction/differences-git
Getting started: https://sapling-scm.com/docs/introduction/getting-started

## Update log

- 2026-12-26: Initial file. Drills 1-2 consolidated above.
