# Viral Microgame Factory

This repository now contains three playable local browser microgames plus the
agent pipeline used to generate future factory output.

## Play Current Games

Open any game directly in a browser:

```text
games/pulse-sorter/index.html
games/orbit-shepherd/index.html
games/echo-lanes/index.html
```

Each game is plain HTML/CSS/JS with no external dependencies or network calls.

## Validate Outputs

Run the local validator with the Python standard library:

```bash
python3 scripts/validate_factory.py
```

The validator checks for at least three game folders, required `index.html` and
`README.md` files, inline HTML/CSS/JS, visible gameplay signals, interactivity,
README coverage, and no external network references.

## Agent Pipeline

Python controls the pipeline. Agents handle local stage work. The filesystem is
the interface between stages.

Pipeline:

```text
Viral_Analyst
  -> Idea_Generator
  -> Idea_Curator
  -> Game_Builder x N in parallel
  -> Game_Reviewer
```

Generated output will be written under:

```text
viral_game_factory/
├── VIRAL_PATTERNS.md
├── IDEA_POOL.md
├── SELECTED_IDEAS.md
├── selected_ideas.json
├── RANKING.md
├── ranking.json
└── games/
    └── <slug>/
        ├── GAME_BRIEF.md
        ├── index.html
        └── README.md
```

Run later from this directory or the repo root:

```bash
uv run python viral-microgame-factory/pipeline.py
```

The script expects `OPENAI_API_KEY` in `.env` or the shell environment.
