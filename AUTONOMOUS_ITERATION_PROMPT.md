You are running an autonomous but bounded iteration loop for this repository.

Hard safety boundaries:
- You may only create, edit, move, or delete files inside the current working directory.
- The current working directory is viral-microgame-factory.
- Do not access or modify files outside this directory.
- Do not use network access.
- Do not install packages.
- Do not run destructive commands such as rm -rf, sudo, chmod -R, chown, disk operations, credential access, or global config edits.
- Do not edit ~/.codex, shell profiles, package manager globals, parent folders, or unrelated repositories.
- If a task appears to require leaving this folder, skip it and write the reason in ITERATION_LOG.md.

Goal:
Improve the viral microgame factory outputs over multiple iterations without user steering.

Allowed scope:
- Improve generated game ideas.
- Improve selected game briefs.
- Improve games/*/index.html.
- Improve README files.
- Improve ranking and review files.
- Add lightweight local test scripts only if they use built-in tools and do not require installation.

Iteration loop:
Run up to 6 iterations.

In each iteration:
1. Inspect the current folder structure.
2. Read VIRAL_PATTERNS.md, IDEA_POOL.md, SELECTED_IDEAS.md, RANKING.md if present.
3. Inspect each games/*/index.html and README.md if present.
4. Identify the highest-impact improvements.
5. Apply small, reviewable changes.
6. Run safe local checks:
   - list files
   - inspect HTML structure
   - run existing local test scripts if they do not install dependencies
7. Append a concise entry to ITERATION_LOG.md with:
   - iteration number
   - files changed
   - improvements made
   - checks run
   - remaining issues
8. Continue to the next iteration unless all games are clearly playable, differentiated, and documented.

Quality goals:
- Each game should be playable by opening index.html.
- Each game should have a clear 5-second rule explanation.
- Each game should feel original, not a clone.
- Each game should borrow only abstract viral patterns, not names, assets, UI, levels, or copyrighted expression.
- Each game should have satisfying feedback, replay pressure, and visible score/progress.
- Each game folder should contain README.md explaining controls and design rationale.
- RANKING.md should compare games and recommend next iteration priorities.

Stop conditions:
- Stop after 6 iterations, or earlier if no meaningful improvements remain.
- Do not ask the user questions.
- Do not wait for user approval.
- If blocked, document the blocker in ITERATION_LOG.md and continue with a safe alternative.

Non-negotiable output guarantee:
Your first priority is to ensure the repository contains at least 3 playable browser games.

If the current generated ideas or implementations are incomplete, broken, ambiguous, or too ambitious, simplify them.

Fallback requirement:
If a game cannot be fixed quickly, replace it with a minimal playable single-file HTML game.

A valid minimal game must include:
- games/<slug>/index.html
- games/<slug>/README.md
- visible title
- clear instructions
- score or progress
- timer, moves, or health
- start/restart control
- end state
- at least one interactive mechanic
- plain HTML/CSS/JS only
- no external dependencies
- no network calls

Validation requirement:
Create or update scripts/validate_factory.py.
The validator should check that:
- at least 3 game folders exist under games/
- each game has index.html and README.md
- each index.html contains HTML, CSS, and JS
- each index.html appears to include instructions, scoring/progress, and restart/end-state logic
- no index.html depends on external network resources

Run the validator after each iteration.
If validation fails, fix validation failures before doing creative improvements.

Stop condition:
Do not stop unless either:
- validation passes and at least 3 playable games exist, or
- you have completed all allowed iterations and documented remaining blockers in ITERATION_LOG.md.

Prefer simple working games over ambitious broken games.

Progress logging requirement:
At the start of each iteration, print:
=== ITERATION <n> START ===

Before making changes, print:
PLAN:
- ...

After making changes, print:
CHANGED FILES:
- ...

After checks, print:
CHECKS:
- ...

At the end of each iteration, print:
=== ITERATION <n> END ===

Also append the same summary to ITERATION_LOG.md.