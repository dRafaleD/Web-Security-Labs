# Day 61 — Pagination Snapshot Revisions

## Concept
A cursor bound to a fixed snapshot must be rejected when that snapshot is unavailable. Do not silently continue over a different dataset.

## Practice
Read [lab.py](lab.py), predict each assertion, then run `python lab.py`. Change one boundary input and record expected versus observed behavior.

## Challenge
Compare a current, expired and wrong-tenant synthetic snapshot. Assume the cursor signature was already verified.

Use synthetic local data only. [Türkçe](notes.tr.md)
