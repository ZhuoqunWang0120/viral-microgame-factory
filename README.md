# Viral Microgame Factory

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
