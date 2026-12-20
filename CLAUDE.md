# CLAUDE.md — FDE Interview Prep Assistant

## What we're building

A small FastAPI application for practising Forward Deployed Engineer interviews.

The app provides interview questions grouped by round, scores candidate answers
against a four-category rubric, and records results for progress tracking. The
rubric has four categories scored from 0–5, for a maximum total of 20.

This is a workshop project, so some placeholders, bugs, and refactoring exercises
are intentional. Implement only the exercise currently being requested; do not
silently complete unrelated workshop stages.

## Stack

- Python 3.11+
- FastAPI served by Uvicorn
- Pydantic v2 for request and response validation
- Plain JSON and Markdown files for storage — no database
- OpenAI API for optional real scoring
- Deterministic mock scorer when `OPENAI_API_KEY` is unset
- pytest, Ruff, and mypy for validation

The OpenAI model identifier belongs in `app/config.py` as `MODEL_ID`.

## Project layout

- `app/`: application code, endpoint handlers, schemas, storage, configuration,
  and scoring
- `data/`: interview questions, scoring rubric, and persisted result records
- `resources/`: Markdown interview guides used by the later MCP exercise
- `tests/`: pytest tests and fixtures

Key files:

- `app/main.py`: FastAPI routes
- `app/models.py`: Pydantic request and response schemas
- `app/data.py`: all question, rubric, and result file access
- `app/scoring.py`: mock and OpenAI scoring logic
- `app/config.py`: paths, model selection, API key, and mock/real-mode switch
- `data/questions.json`: interview question bank
- `data/rubric.md`: scoring criteria
- `data/results.json`: saved scorecards

## Architecture and flow

1. `app/main.py` validates requests through Pydantic models.
2. Route handlers obtain data or persist results through `app/data.py`.
3. `app/scoring.py` turns an answer into category scores and a final scorecard.
4. Responses are returned using the schemas in `app/models.py`.

Keep disk access in `app/data.py`. The other application modules should not read
or write the JSON files directly.

## Conventions

- Type-hint function parameters and return values.
- Prefer small, explicitly named functions over clever or deeply nested code.
- Prioritize clarity and explainability over abstraction.
- Put application settings and the model identifier in `app/config.py`.
- Put every LLM prompt in a named constant in `app/scoring.py`, never inline in
  an API call.
- Validate request and response boundaries with Pydantic models.
- Use `HTTPException` for expected API errors and return structured JSON errors.
- Do not expose stack traces, credentials, or internal exception details to
  clients.
- Keep tests deterministic, fast, and entirely offline; mock network behavior
  when a test needs it.
- Add focused tests for new or corrected behavior rather than changing tests to
  make a failure disappear.
- Preserve the rubric's four categories and 20-point maximum unless the rubric
  contract is deliberately changed.
- Keep comments only for non-obvious logic or intentional workshop markers.

## Guardrails for the agent

- Read the relevant files and existing tests before proposing a change.
- Show the plan before large changes and the diff before applying workshop
  changes where requested.
- Work in small, verifiable steps: one feature, then tests, then validation.
- Do not read, display, create, or commit secrets in `.env`.
- Never commit `.env`; update `.env.example` only with non-secret examples.
- Treat seeded workshop bugs and stubs as intentional. Change them only when the
  current task asks for it.
- Do not fix an incorrect test to hide a production bug.
- Do not call the OpenAI API from tests.
- Do not mutate `data/results.json` accidentally during test execution; use the
  restoration fixture in `tests/conftest.py`.
- Run the smallest relevant tests after changes, then broaden validation when
  needed.
- Do not make unrelated refactors or formatting changes in the same task.

## How to run

Create and activate the environment:

```powershell
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
```

Run the app:

```powershell
uvicorn app.main:app --reload
```

Open the interactive API documentation:

```text
http://127.0.0.1:8000/docs
```

Run validation:

```powershell
pytest -q
ruff check app tests
mypy app
```

Optional real scoring:

```powershell
Copy-Item .env.example .env
```

Set `OPENAI_API_KEY` and, optionally, `OPENAI_MODEL` in the new `.env` file, then
start Uvicorn with that file loaded:

```powershell
uvicorn app.main:app --reload --env-file .env
```

Without an OpenAI key, the application uses the offline mock scorer and no
network call is made.
