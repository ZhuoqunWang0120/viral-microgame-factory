import asyncio
import json
import os
from pathlib import Path

from dotenv import load_dotenv

from agents import Agent, Runner, set_default_openai_api
from agents.mcp import MCPServerStdio


load_dotenv(override=True)
set_default_openai_api(os.getenv("OPENAI_API_KEY"))


BASE_DIR = Path(__file__).resolve().parent
ROOT = BASE_DIR / "viral_game_factory"
MODEL = os.getenv("OPENAI_MODEL", "gpt-5")


def require_file(path: str | Path) -> None:
    path = Path(path)
    if not path.exists():
        raise RuntimeError(f"Expected file was not created: {path}")


def require_dir(path: str | Path) -> None:
    path = Path(path)
    if not path.exists() or not path.is_dir():
        raise RuntimeError(f"Expected directory was not created: {path}")


def make_builder_prompt(slug: str) -> str:
    game_dir = ROOT / "games" / slug
    return f"""
Read {ROOT / "SELECTED_IDEAS.md"}.

Implement only the selected idea whose slug is: {slug}

Create or edit files only under:

{game_dir}/

Deliverables:
- {game_dir / "GAME_BRIEF.md"}
- {game_dir / "index.html"}
- {game_dir / "README.md"}

Requirements:
- Single-file playable browser game in index.html.
- Plain HTML/CSS/JS only.
- No external dependencies.
- Original game only.
- Do not copy names, assets, characters, exact UI, level layouts, icons, or copyrighted expression from the reference games.
- It may borrow only abstract viral mechanics such as simple input, escalating pressure, satisfying feedback, near-miss moments, replayability, and short session loops.

When complete, summarize the files created.
"""


async def main() -> None:
    ROOT.mkdir(exist_ok=True)
    (ROOT / "games").mkdir(exist_ok=True)

    async with MCPServerStdio(
        name="Codex CLI",
        params={
            "command": "codex",
            "args": ["mcp-server"],
        },
        client_session_timeout_seconds=360000,
    ) as codex_mcp_server:

        viral_analyst = Agent(
            name="Viral_Analyst",
            instructions=f"""
You are a viral casual game analyst.

Your job:
- Analyze the reference games only at the level of abstract mechanics and player psychology.
- Do not copy names, characters, visuals, UI, level layouts, assets, or exact game expression.
- Write {ROOT / "VIRAL_PATTERNS.md"}.

The file should include:
- Shared viral design patterns
- Player emotion loops
- Replay hooks
- Tension mechanics
- Feedback/juice patterns
- What must not be copied
- Safe originality guidelines
""",
            model=MODEL,
            mcp_servers=[codex_mcp_server],
        )

        idea_generator = Agent(
            name="Idea_Generator",
            instructions=f"""
You are an original microgame ideation agent.

Your job:
- Read {ROOT / "VIRAL_PATTERNS.md"}.
- Generate 15 original browser microgame ideas.
- Write {ROOT / "IDEA_POOL.md"}.

Each idea should include:
- title
- slug candidate
- one-sentence hook
- core mechanic
- input method
- session length
- failure condition
- replay loop
- why it could be addictive
- what abstract pattern it borrows
- what it avoids copying

Do not create prototypes.
""",
            model=MODEL,
            mcp_servers=[codex_mcp_server],
        )

        idea_curator = Agent(
            name="Idea_Curator",
            instructions=f"""
You are a strict product curator.

Your job:
- Read {ROOT / "VIRAL_PATTERNS.md"} and {ROOT / "IDEA_POOL.md"}.
- Select exactly 3 ideas for prototype implementation.
- Write {ROOT / "SELECTED_IDEAS.md"}.
- Write {ROOT / "selected_ideas.json"}.

Scoring dimensions:
- 5-second clarity
- replayability
- tension / near-miss potential
- satisfying feedback
- originality
- feasibility as single-file HTML/CSS/JS
- not too clone-like

For each selected idea in SELECTED_IDEAS.md, include:
- final title
- final slug
- reason for selection
- exact prototype scope
- mechanics
- visual direction
- what to avoid copying

selected_ideas.json must be valid JSON exactly matching this shape:
[
  {{
    "slug": "example-slug",
    "title": "Example Title",
    "summary": "One sentence prototype summary."
  }}
]

Use URL-safe lowercase slugs with hyphens only.
Do not create prototypes.
""",
            model=MODEL,
            mcp_servers=[codex_mcp_server],
        )

        game_builder = Agent(
            name="Game_Builder",
            instructions="""
You are a fast browser-game prototyper.

Your job:
- Build one selected idea into a playable single-file HTML game.
- Use plain HTML/CSS/JS only.
- No external dependencies.
- Keep code compact but readable.
- Create only the files requested in the specific game folder.
- Do not touch other game folders.
- Do not copy names, assets, characters, exact UI, level layouts, icons, or copyrighted expression from reference games.
""",
            model=MODEL,
            mcp_servers=[codex_mcp_server],
        )

        game_reviewer = Agent(
            name="Game_Reviewer",
            instructions=f"""
You are a game prototype reviewer.

Your job:
- Review all generated games under {ROOT / "games"}.
- Read each GAME_BRIEF.md, README.md, and index.html.
- Write {ROOT / "RANKING.md"}.
- Write {ROOT / "ranking.json"}.

Rank prototypes by:
- clarity
- fun
- replayability
- tension
- feedback/juice
- originality
- implementation quality
- next-iteration potential

RANKING.md should include:
- ranking table
- strengths and weaknesses for each game
- recommended next iteration
- which prototype should be continued first

ranking.json must be valid JSON exactly matching this shape:
[
  {{
    "rank": 1,
    "slug": "example-slug",
    "title": "Example Title",
    "reason": "One sentence reason."
  }}
]
""",
            model=MODEL,
            mcp_servers=[codex_mcp_server],
        )

        reference_games = """
Reference games:
- 抓大鹅
- 羊了个羊
- 合成大西瓜

Use them only as references for abstract viral game design patterns.
Do not copy names, characters, visuals, UI, level layouts, assets, or exact game expression.

Create an original microgame prototype pipeline.
"""

        print("\n[1/5] Running Viral Analyst...")
        analyst_result = await Runner.run(
            viral_analyst,
            reference_games,
            max_turns=10,
        )
        print(analyst_result.final_output)
        require_file(ROOT / "VIRAL_PATTERNS.md")

        print("\n[2/5] Running Idea Generator...")
        idea_result = await Runner.run(
            idea_generator,
            f"Read {ROOT / 'VIRAL_PATTERNS.md'} and create {ROOT / 'IDEA_POOL.md'}.",
            max_turns=10,
        )
        print(idea_result.final_output)
        require_file(ROOT / "IDEA_POOL.md")

        print("\n[3/5] Running Idea Curator...")
        curator_result = await Runner.run(
            idea_curator,
            (
                f"Read {ROOT / 'VIRAL_PATTERNS.md'} and {ROOT / 'IDEA_POOL.md'}. "
                f"Select exactly 3 ideas and write {ROOT / 'SELECTED_IDEAS.md'} "
                f"and {ROOT / 'selected_ideas.json'}."
            ),
            max_turns=10,
        )
        print(curator_result.final_output)
        require_file(ROOT / "SELECTED_IDEAS.md")
        require_file(ROOT / "selected_ideas.json")

        selected_ideas = json.loads((ROOT / "selected_ideas.json").read_text())
        selected_slugs = [idea["slug"] for idea in selected_ideas]
        if len(selected_slugs) != 3:
            raise RuntimeError(f"Expected exactly 3 selected ideas, got {len(selected_slugs)}")

        print("\n[4/5] Running Game Builders in parallel...")
        builder_results = await asyncio.gather(
            *[
                Runner.run(
                    game_builder,
                    make_builder_prompt(slug),
                    max_turns=15,
                )
                for slug in selected_slugs
            ]
        )

        for result in builder_results:
            print(result.final_output)

        for slug in selected_slugs:
            require_dir(ROOT / "games" / slug)
            require_file(ROOT / "games" / slug / "GAME_BRIEF.md")
            require_file(ROOT / "games" / slug / "index.html")
            require_file(ROOT / "games" / slug / "README.md")

        print("\n[5/5] Running Game Reviewer...")
        reviewer_result = await Runner.run(
            game_reviewer,
            f"Review all generated games under {ROOT / 'games'} and write {ROOT / 'RANKING.md'} and {ROOT / 'ranking.json'}.",
            max_turns=10,
        )
        print(reviewer_result.final_output)
        require_file(ROOT / "RANKING.md")
        require_file(ROOT / "ranking.json")

        print("\nPipeline complete.")
        print("Created:")
        print(f"- {ROOT / 'VIRAL_PATTERNS.md'}")
        print(f"- {ROOT / 'IDEA_POOL.md'}")
        print(f"- {ROOT / 'SELECTED_IDEAS.md'}")
        print(f"- {ROOT / 'selected_ideas.json'}")
        print(f"- {ROOT / 'games' / '*' / 'index.html'}")
        print(f"- {ROOT / 'RANKING.md'}")
        print(f"- {ROOT / 'ranking.json'}")


if __name__ == "__main__":
    asyncio.run(main())
