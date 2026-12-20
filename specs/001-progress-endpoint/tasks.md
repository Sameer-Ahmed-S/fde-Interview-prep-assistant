# Progress Endpoint Tasks

## 1. Define the progress response schema

- Add a typed response model with `rounds_practised: int` and
  `average_total_score: float`.
- Review independently: the model rejects incompatible response values and is
  importable by the route layer.

## 2. Define the persisted result shape

- Add a typed result model requiring top-level `round` and `total` fields.
- Review independently: a record missing either field fails validation at the
  data boundary.

## 3. Load saved results through the data layer

- Add a data function that reads `data/results.json` and returns validated
  result models.
- Review independently: all JSON access stays in `app/data.py`, and loading a
  valid array returns typed records without modifying the file.

## 4. Implement attempt counting

- Make `GET /progress` count every saved result, including repeated rounds.
- Review independently: three records with duplicate round names return
  `rounds_practised` as `3`.

## 5. Implement average-total calculation

- Calculate the arithmetic mean of all top-level `total` values.
- Review independently: totals `12`, `18`, and `15` return an average of `15.0`.

## 6. Handle empty history

- Return a valid response without dividing by zero when
  `data/results.json` is empty.
- Review independently: an empty array returns
  `{"rounds_practised": 0, "average_total_score": 0.0}`.

## 7. Add endpoint tests

- Cover successful aggregation, duplicate-round attempts, and empty history.
- Use isolated test data so the tracked `data/results.json` is not mutated.
- Review independently: the focused progress tests pass and clearly encode the
  agreed response contract.

## 8. Update endpoint documentation

- Mark `GET /progress` as implemented and document that counts represent saved
  attempts and the average is calculated across those attempts.
- Review independently: the README response description matches the endpoint
  behavior and empty case.

## 9. Validate the completed feature

- Run the focused endpoint tests, full pytest suite, Ruff, and mypy.
- Confirm `data/results.json` is unchanged after tests.
- Review independently: all checks pass and no result data is accidentally
  persisted by the test run.
