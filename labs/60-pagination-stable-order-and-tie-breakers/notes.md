# Day 60 — Pagination Stable Order and Tie Breakers

## Concept

A timestamp alone may not uniquely order rows. Use an immutable composite ordering key and strict greater-than comparison to avoid losing rows at tied timestamps. Apply the authenticated tenant filter before selecting rows. This in-memory model assumes a fixed dataset and a cursor already authenticated and scope-validated; production databases also need appropriate indexes and snapshot semantics.

## Worked example

Tenant a contains (10,1), (10,2), (11,3). Page size 1 returns (10,1); the next page starts strictly after that key and includes (10,2). Tenant b's rows are absent.

## Local practice

Read the [implementation](lab.py), predict its output and run the tests.

```sh
python -m unittest -v test_lab.py
```

Inspect the [tests](test_lab.py); change one boundary value and record the expected result.

## Mini challenge

Walk the fixed dataset using page sizes 1, 2 and 3; assert the combined items are identical. Document how inserts between pages change the assumptions.

## Review

- What assumptions support the result?
- When should the system abstain?
- Which additional checks would production require?

Use synthetic local data only.

[Türkçe](notes.tr.md)
