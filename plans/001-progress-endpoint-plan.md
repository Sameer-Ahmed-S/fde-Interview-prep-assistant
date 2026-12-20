# Plan: Add GET /progress

## Problem and approach

Add a typed FastAPI endpoint that reports progress from the persisted score
history in `data/results.json`. Keep all file access in `app/data.py`.

The response contract will be:

```json
{
  "rounds_practised": 2,
  "average_total_score": 16.0
}
```

`rounds_practised` counts all saved attempts, including repeated `round`
values. `average_total_score` is the arithmetic mean of top-level `total`
values. If no records exist, it is `0.0`.

## Files to change

1. `app/models.py`
   - Add a Pydantic `ProgressResponse` model with an integer
     `rounds_practised` field and a float `average_total_score` field.
   - Add a small persisted-result schema for the `round` and `total` fields
     used by the progress calculation, so malformed stored records fail at
     the data boundary rather than being accessed through untyped dictionary
     keys.

2. `app/data.py`
   - Add a `load_results()` function that reads and parses
     `data/results.json` through `DATA_DIR`.
   - Validate loaded entries with the persisted-result schema and return typed
     records. Do not read the JSON directly from the route.

3. `app/main.py`
   - Import `ProgressResponse`.
   - Add `GET /progress`.
   - Load results through `app.data`, count saved attempts, calculate the
     average, and explicitly return `0.0` when the list is empty.

4. `tests/test_progress.py`
   - Add endpoint tests using a temporary `results.json` or a narrowly scoped
     loader substitution; do not modify the tracked result file.
   - Cover at least:
     - an empty history returns `0` rounds and `0.0`;
     - repeated attempts in one round each contribute to the count;
     - multiple rounds and totals produce the correct arithmetic mean.

5. `README.md`
   - Mark `GET /progress` as implemented in the endpoint table.
   - Document the response fields and empty-history behavior so the chosen
     semantics are visible to API consumers.

`data/results.json`, `app/config.py`, `app/scoring.py`, and the existing
`POST /score` stub do not need changes for this feature.

## Order of work

1. Define the response and persisted-result Pydantic schemas.
2. Add `load_results()` to the data-access layer.
3. Implement `GET /progress` from the typed records.
4. Add focused endpoint and edge-case tests.
5. Update the endpoint documentation.
6. Run the progress tests together with the existing basic endpoint tests.
7. Run Ruff and mypy, then broaden to the full pytest suite if targeted checks
   pass.

## Breakage and easy mistakes

- Counting distinct `round` values instead of every result will undercount
  repeated practice attempts.
- Dividing by zero for an empty `results.json` will make the new endpoint fail
  before it has any history.
- Reading the file in `app/main.py` would violate the project's storage
  boundary; the route must use `app/data.py`.
- Validating only the response while trusting raw stored dictionaries would
  allow missing or wrongly nested fields to fail inside the route.
- An integer-only response type could serialize an expected float as `0`
  instead of `0.0`; use a float field and do not round unless that requirement
  is added later.
- Tests must not write to the tracked `data/results.json`; use temporary data
  or monkeypatch the loader and rely on `tests/conftest.py` for restoration as
  a backstop.
- The endpoint can be correct while the future score-saving path remains
  incompatible if the two sides use different result field names or nesting.

## Single riskiest assumption

Every saved record has top-level `round` and `total` fields. This is risky
because `POST /score` is still a stub and `data/results.json` currently has no
sample records, so the producer and consumer contracts are not yet proven
against each other.
