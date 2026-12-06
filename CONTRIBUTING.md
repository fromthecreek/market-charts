# Contributing

Small changes are welcome.

1. Fork the repo and create a branch.
2. Install for development: `pip install -e ".[test]"`.
3. Run the tests: `pytest`. They must pass.
4. Open a pull request. Say what changed and why.

## Rules for new examples

- Use official public data only. Save the data as a CSV in `data/` and add a source note to `data/SOURCES.md`.
- Put the full citation in the chart footer with `source=`.
- Keep titles factual. Calculate numbers from the data in the script. Do not type them by hand.
- Render the chart, look at the PNG, and fix any clipped or overlapping text before you commit.
- Keep the palette. Use red only for a negative value or one highlight.

## Style

Short sentences. Plain words. No secrets, no personal data, no private data.
