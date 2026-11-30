# Day 58 — Tenant-Scoped Keyset Pagination

## Concept

Authorize rows before keyset paging. A cursor is a position, not authorization; bind scope to the authenticated viewer. Stable unique keys reduce offset drift but do not give snapshot consistency. Real opaque cursors require integrity and expiry.

## Worked example

A: 1,3,5; B: 2. A receives 1,3 then 5; a B-scoped cursor is rejected.

## Run locally

```sh
python keyset.py
python -m unittest -v test_lab.py
```

Inspect [implementation](keyset.py) and [regression tests](test_lab.py). Predict the negative and boundary outcomes before running.

## Mini challenge

Insert a record before the cursor and explain why it does not appear on the next page.

## Evidence limits

Use only the supplied synthetic data. Document assumptions and unknown outcomes; this is not a production control.
