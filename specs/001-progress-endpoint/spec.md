# Progress Endpoint Specification

## Why

Provide a simple view of interview-practice progress without requiring the
client to parse saved scorecards.

## Response

`GET /progress` returns:

```json
{
  "rounds_practised": 3,
  "average_total_score": 15.0
}
```

- `rounds_practised`: number of saved practice attempts, including repeated
  attempts in the same round.
- `average_total_score`: arithmetic mean of all saved top-level `total` values.

## Acceptance criteria

- Reads the saved results through the data-access layer.
- Counts every result record as one practised round.
- Returns the mean total across all result records.
- Returns `{"rounds_practised": 0, "average_total_score": 0.0}` when there are no
  results.
- Returns a typed JSON response with an integer count and numeric average.
- Does not modify `data/results.json`.

## Data source

Reads `data/results.json` and uses each record's top-level `total` field.
Malformed records without a valid `total` are outside the successful response
contract and fail validation.

## Out of scope

- Per-round statistics or distinct-round counts.
- Category-level averages, trends, or recommendations.
- Pagination, filtering, authentication, or user-specific histories.
- Writing, deleting, or otherwise changing saved results.
