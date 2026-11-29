# Reflection: Git & GitHub Workflow Demo

## Project

`git-version-control-demo` — a small Python command-line calculator (`calculator.py`)
with a `README.md`, hosted at
https://github.com/kushalt1011-dev/git-version-control-demo

## What was done

1. `git init -b main`, initial commit, `git remote add origin`, `git push -u origin main`.
2. Created two branches from the same base commit:
   - `feature-scientific` — added a `power()` function, a `**` operator, and changed
     the banner and README description.
   - `feature-history` — added a `HISTORY` list and a `history` command, and changed
     the *same* banner lines and *same* README sentence.
3. Merged `feature-scientific` into `main` first (clean merge, pushed).
4. Merged `feature-history` into `main` — Git reported conflicts in both
   `README.md` and `calculator.py`.
5. Resolved the conflicts manually, committed the merge, and pushed.
6. Demonstrated `git pull` by pushing a commit from a second clone and pulling it
   into the original working copy (fast-forward).

## The merge conflict

Both branches edited the same lines:

- `README.md`: the "About" sentence. `feature-scientific` wrote
  *"A scientific command-line calculator with advanced math functions."* while
  `feature-history` wrote *"A command-line calculator with persistent calculation
  history."* Git could not decide which version was correct.
- `calculator.py`: the two `print(...)` banner lines in `main()`. One branch
  printed `"Scientific Calculator"`, the other `"Calculator with History"`.

Git marked the conflicted regions with `<<<<<<< HEAD`, `=======`, and
`>>>>>>> feature-history` markers and stopped the merge until they were resolved.

## How it was resolved

I inspected the conflict with `git status` and `git diff`, then edited both files
to keep the intent of *both* branches:

- README: *"A scientific command-line calculator with advanced math functions and
  persistent calculation history."*
- `calculator.py`: banner changed to `"Scientific Calculator with History"` and the
  hint line updated to mention `2 ** 8` and `history`. The `power()` function,
  `**` operator, `HISTORY` list, and `history` command from the two branches all
  coexist in the merged file.

After verifying the program ran correctly, I ran `git add -A`,
`git commit --no-edit` (completing the merge), and `git push`.

## What I learned

- **Branches are cheap, merges are where reality collides.** Two branches that
  never touch the same lines merge automatically; the moment two people (or two
  versions of yourself) edit the same line, Git stops and asks a human to decide.
  This is a feature, not a bug — it prevents silent data loss.
- **Conflict markers are a negotiation, not a deletion.** Resolving means
  understanding *both* sides and combining intent, which is why mechanical
  "accept ours/theirs" choices are usually wrong.
- **Small, frequent commits and pulls reduce conflict pain.** The longer a branch
  lives without syncing with `main`, the more likely overlapping edits become.
- **Git is distributed, GitHub is just a meeting point.** `push`/`pull`/`clone`
  work because every clone holds the full history; the remote is a shared
  synchronization point rather than the single source of truth.
- Merge conflicts are a normal part of collaboration — the skill is reading
  `git status`/`git diff` calmly and resolving deliberately.
