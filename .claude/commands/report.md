---
description: Summarize FDE interview practice progress from saved results
---

Read `data/results.json` and produce a concise progress report. Do not modify the
file.

If the JSON array is empty, respond:

```text
No practice results yet. Complete one scored interview round to generate a report.
```

Otherwise, use the saved result records to calculate and report:

1. **Rounds practised** — count every saved result, including repeated attempts
   of the same round.
2. **Average total** — the arithmetic mean of each record's top-level `total`,
   formatted as `X.X/20`.
3. **Weakest rubric category** — inspect each record's `categories` array,
   group scores by category `name`, calculate the average for each category, and
   select the lowest average. Include its average as `X.X/5`. Break ties using
   this rubric order: Clarifying questions, Decomposition, Risk identification,
   Communication.
4. **One focus for next practice** — give exactly one specific, actionable
   recommendation for the weakest category. Use the category guidance from
   `data/rubric.md`.

Use this output shape:

```markdown
## Practice report

- **Rounds practised:** <count>
- **Average total:** <average>/20
- **Weakest rubric category:** <category> (<average>/5)
- **Focus next:** <one actionable recommendation>
```

Base all calculations only on `data/results.json`; do not invent missing
results, categories, or scores. If the records are malformed or omit a required
`total` or `categories` value, state clearly that the report cannot be generated
and identify the missing field without exposing unrelated file contents.
