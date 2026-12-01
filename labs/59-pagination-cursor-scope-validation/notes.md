# Day 59 — Pagination Cursor Scope Validation

## Concept

Check a decoded and already authenticated cursor against trusted tenant and query context before using its position. This exercise does not authenticate tokens or replace database authorization; both are required in production.

## Worked example

tenant=a, query=recent, after=10, expires=100: at 99 return 10. At 100 or for tenant b reject.

## Local practice

1. Read [the implementation](lab.py); predict the example's outcome.
2. In this directory run:

```sh
python -m unittest -v test_lab.py
```

3. Review [the regression tests](test_lab.py) and identify each boundary condition.
4. Change one synthetic input and record expected versus observed results.

## Mini challenge

Add a query-builder test ensuring authenticated tenant filtering is always applied.

## Review

- Which assumptions are needed for the result?
- Which boundary case changes the decision?
- What does this model not establish about a real system?

Use synthetic local data only; no external service is required.

[🇹🇷 Türkçe](notes.tr.md)
