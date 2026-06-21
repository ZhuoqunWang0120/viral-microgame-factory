# Iteration Log

## Iteration 1

PLAN:
- Create baseline factory docs because `VIRAL_PATTERNS.md`, `IDEA_POOL.md`, `SELECTED_IDEAS.md`, and `RANKING.md` were absent.
- Add three minimal playable browser games under `games/`.
- Add `scripts/validate_factory.py`, run it, and fix validation failures before creative improvements.

CHANGED FILES:
- `VIRAL_PATTERNS.md`
- `IDEA_POOL.md`
- `SELECTED_IDEAS.md`
- `RANKING.md`
- `scripts/validate_factory.py`
- `games/pulse-sorter/index.html`
- `games/pulse-sorter/README.md`
- `games/orbit-shepherd/index.html`
- `games/orbit-shepherd/README.md`
- `games/echo-lanes/index.html`
- `games/echo-lanes/README.md`

IMPROVEMENTS MADE:
- Established originality and viral-pattern guardrails.
- Added three playable single-file HTML games with instructions, scoring/progress, restart controls, end states, and no external dependencies.
- Added local validation for game count, required files, inline HTML/CSS/JS, gameplay signals, and network-free HTML.

CHECKS:
- `find . -maxdepth 3 -type f | sort`
- Python `html.parser` inspection for each game index.
- `python3 scripts/validate_factory.py` passed.

REMAINING ISSUES:
- Games are playable but feedback/juice is basic.
- `orbit-shepherd` may need tuning after manual play.

## Iteration 2

PLAN:
- Fix `orbit-shepherd` spark collision so one overlap cannot drain all shields instantly.
- Add small feedback bursts to `pulse-sorter` and clearer state feedback to `echo-lanes`.
- Refresh ranking/readmes to reflect current mechanics and remaining tuning priorities.

CHANGED FILES:
- `games/pulse-sorter/index.html`
- `games/orbit-shepherd/index.html`
- `games/echo-lanes/index.html`
- `games/orbit-shepherd/README.md`
- `games/echo-lanes/README.md`
- `RANKING.md`

IMPROVEMENTS MADE:
- Added score burst animation to Pulse Sorter.
- Added Orbit Shepherd post-hit invulnerability so shields drain fairly.
- Added Echo Lanes locked preview state so input timing is clearer.
- Updated ranking and README notes to match the current prototypes.

CHECKS:
- `find . -maxdepth 3 -type f | sort`
- Python `html.parser` inspection for each game index.
- `python3 scripts/validate_factory.py` passed.

REMAINING ISSUES:
- No keyboard controls yet.
- Manual browser playtesting would still be useful for tuning feel.

## Iteration 3

PLAN:
- Add keyboard controls where they naturally fit: `1/2/3` for Pulse Sorter, `1/2/3/4` for Echo Lanes, and arrow/WASD nudges for Orbit Shepherd.
- Update README control sections so every game documents mouse/touch and keyboard paths.
- Tighten the validator to require at least one button and at least one event listener per game HTML.

CHANGED FILES:
- `games/pulse-sorter/index.html`
- `games/pulse-sorter/README.md`
- `games/orbit-shepherd/index.html`
- `games/orbit-shepherd/README.md`
- `games/echo-lanes/index.html`
- `games/echo-lanes/README.md`
- `scripts/validate_factory.py`
- `RANKING.md`

IMPROVEMENTS MADE:
- Added keyboard controls and Enter-to-start support across the games.
- Documented keyboard and pointer controls in each game README.
- Strengthened validation for obvious interactivity signals.
- Updated ranking priorities after keyboard work landed.

CHECKS:
- `find . -maxdepth 3 -type f | sort`
- Python `html.parser` inspection for each game index, including button and event-listener counts.
- `python3 scripts/validate_factory.py` passed.

REMAINING ISSUES:
- Manual browser playtesting remains the main unverified area.
- End-state summaries are functional but still simple.

## Iteration 4

PLAN:
- Update the root `README.md` so it reflects the current playable local outputs and validator command.
- Add concise `GAME_BRIEF.md` files for the three selected games to make the briefs explicit.
- Extend validation to check README control/design coverage and rerun all checks.

CHANGED FILES:
- `README.md`
- `scripts/validate_factory.py`
- `games/pulse-sorter/GAME_BRIEF.md`
- `games/orbit-shepherd/GAME_BRIEF.md`
- `games/echo-lanes/GAME_BRIEF.md`

IMPROVEMENTS MADE:
- Documented how to open the current games directly.
- Documented the local validation command and coverage.
- Added selected-game briefs covering rules, controls, pressure, feedback, and originality boundaries.
- Strengthened validation for README controls and design-rationale sections.

CHECKS:
- `find . -maxdepth 3 -type f | sort`
- Python `html.parser` inspection for each game index plus README coverage check.
- `python3 scripts/validate_factory.py` passed.

REMAINING ISSUES:
- Manual browser playtesting remains the only meaningful next validation step.
- No further small static improvements are needed before playtesting.

## Iteration 5

PLAN:
- Audit the current games for overreliance on reaction speed.
- Pivot all three selected games toward light-strategy casual puzzle loops.
- Keep each game as a playable single-file HTML/CSS/JS prototype with no external dependencies.
- Update briefs, README files, ranking, and design audit to explain the new tactical choice loops.

CHANGED FILES:
- `DESIGN_AUDIT.md`
- `RANKING.md`
- `ITERATION_LOG.md`
- `games/pulse-sorter/index.html`
- `games/pulse-sorter/GAME_BRIEF.md`
- `games/pulse-sorter/README.md`
- `games/orbit-shepherd/index.html`
- `games/orbit-shepherd/GAME_BRIEF.md`
- `games/orbit-shepherd/README.md`
- `games/echo-lanes/index.html`
- `games/echo-lanes/GAME_BRIEF.md`
- `games/echo-lanes/README.md`

IMPROVEMENTS MADE:
- Replaced Pulse Sorter's falling reaction clicker with a queue, three-slot buffer, ordered gates, and move budget.
- Replaced Orbit Shepherd's real-time physics steering with a 5x5 limited-move routing puzzle.
- Replaced Echo Lanes' timed memory replay with layered lane stacks, a target order, two buffer slots, and limited moves.
- Added `DESIGN_AUDIT.md` covering each game's old issue, current mechanic, thinky-casual fit, and redesign plan.
- Added a Strategic Casual Puzzle Evaluation section to `RANKING.md`.

CHECKS:
- `find games -maxdepth 2 -type f \( -name 'index.html' -o -name 'README.md' -o -name 'GAME_BRIEF.md' \) | sort`
- `rg -n "https?://|fetch\(|XMLHttpRequest|<script[^>]+src=|<link[^>]+href=|import " games -S` returned no matches.
- `python3 scripts/validate_factory.py` passed.

REMAINING ISSUES:
- Manual browser playtesting is still needed to tune move budgets and confirm the fixed layouts create satisfying near misses.
