The previous workflow succeeded technically, but the games are not fun enough. Most rely too much on reaction speed.

Run a design pivot iteration based on the current repository state.

First, inspect:
- VIRAL_PATTERNS.md
- IDEA_POOL.md
- SELECTED_IDEAS.md
- RANKING.md
- ITERATION_LOG.md if present
- games/*/GAME_BRIEF.md
- games/*/README.md
- games/*/index.html

Create or update DESIGN_AUDIT.md.

For each game, identify:
- current core mechanic
- whether it is too reaction-speed based
- why it does or does not create a “thinky but casual” feeling
- concrete redesign plan

Goal:
Transform the games into light-strategy casual puzzles.

Target feeling:
- The player needs to scan, prioritize, and make small tactical choices.
- The main skill should be choosing the right sequence under visible constraints, not reacting quickly.
- The player should feel: “I almost had it; next time I’ll choose a better sequence.”
- It should not feel like a serious IQ test.
- It should remain simple, casual, and playable in one browser tab.

Avoid:
- pure moving-target clickers
- pure reaction/timing challenges
- endless score chasing without meaningful choices
- games where faster clicking is the main skill

Preferred mechanics:
- limited buffer slots
- layered reveal
- match/clear by order
- spatial crowding
- chain reactions
- risk/reward choices
- limited moves
- visible near-miss failure
- soft 2–4 step planning

Tasks:
1. Review each existing game.
2. Pivot, simplify, or replace each game as needed.
3. Ensure at least 3 playable single-file HTML/CSS/JS games remain.
4. Update each GAME_BRIEF.md and README.md to explain the tactical choice loop.
5. Update RANKING.md with a new section: “Strategic Casual Puzzle Evaluation.”
6. Append a concise summary to ITERATION_LOG.md.

Validation:
- Each games/<slug>/index.html must exist.
- Each game must be playable by opening index.html.
- Each game must have visible instructions.
- Each game must have score/progress or win/loss state.
- Each game must have restart.
- No external dependencies.
- No network calls.

Hard boundaries:
- Only modify files inside the current directory.
- Do not install packages.
- Do not use network.
- Do not edit parent folders or global config.
- Do not ask the user questions.

Prefer simple working strategic games over ambitious broken games.
