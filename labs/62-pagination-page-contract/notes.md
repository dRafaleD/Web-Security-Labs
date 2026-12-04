# Day 62 — Pagination Page Contract

## Concept
Verify ordering and page size before serializing a synthetic response. A continuation key must equal the last returned key when present.

## Practice
Read [lab.py](lab.py), predict each assertion, then run `python lab.py`. Change one boundary input and record expected versus observed behavior.

## Challenge
Add a test for the maximum allowed page size; explain why this is not an authorization check.

Use synthetic local data only. [Türkçe](notes.tr.md)
