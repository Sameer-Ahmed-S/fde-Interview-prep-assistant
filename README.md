# FDE Interview Prep Assistant · checkpoint `00-start`

**Setup.** This folder is the **starting point**: copy it to `my-coach/` and build from here.

A small FastAPI app that runs mock forward-deployed-engineer interviews and scores answers against a rubric. It's the Part A practice app for the *AI-Assisted Coding with Claude Code* session. The step-by-step tasks are in `TASKS.md` at the root of the repo.

## What's waiting for you, on purpose

- ✅ `compute_total()` now counts every category
- ✅ `format_scorecard()` uses flat lookup tables for summary bands
- 📝 a **skeleton `CLAUDE.md`** (completed in M1)
- ✅ `POST /score` now saves scorecards, and `GET /progress` summarizes them

## Run it

If you followed the repo's Quick start, the virtual environment already exists at the repo root: just activate it. Otherwise, from this folder:

```bash
python -m venv .venv
.venv\Scripts\activate            # macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
pytest -q
uvicorn app.main:app --reload     # open http://127.0.0.1:8000/docs
```

No API key needed: without one, scoring uses an offline mock. For real scoring, copy `.env.example` to `.env` and add an OpenAI key. (Claude Code signs in separately, with your Anthropic account.)

## Endpoints at this checkpoint

| Endpoint | State |
|---|---|
| `GET /health`, `GET /rounds`, `GET /questions` | ✅ working |
| `POST /score` | ✅ working: scores and saves each result |
| `GET /progress` | ✅ working: saved practice attempts and average total score |

`GET /progress` returns `rounds_practised`, counting every saved attempt, and
`average_total_score`, calculated across all saved totals. With no saved
results, it returns `0` and `0.0` respectively.

## Interview guides MCP server

Run the stdio server with:

```bash
python mcp/server.py
```

The `interview-guides` server exposes `list_guides` to discover available guide
names and `get_guide(name)` to read one guide's full Markdown.

Copilot registration is shared through the workspace-root `.mcp.json`. Restart
or reload the Copilot session after changing the configuration so the
`interviewGuides` server is loaded.

## Project layout

| Path | What it does |
|---|---|
| `app/main.py` | FastAPI routes |
| `app/models.py` | Pydantic schemas: the shape of every request and response |
| `app/data.py` | Loads questions/rubric and reads/writes result history |
| `app/scoring.py` | The scoring logic (mock scorer, or OpenAI when a key is set) |
| `app/config.py` | Model id, paths, the mock/real switch |
| `data/` | `questions.json`, `rubric.md` (four categories × 5 points), `results.json` |
| `mcp/server.py` | FastMCP server exposing the interview guides |
| `resources/` | Interview guides in Markdown |
| `tests/` | pytest |

**Next:** M1 · Understand & Plan.
