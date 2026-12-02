def page(rows, tenant, after=None, limit=2):
    """Read-only toy dataset; caller supplies an authenticated tenant and cursor."""
    if type(limit) is not int or not 1 <= limit <= 100:
        raise ValueError("invalid page size")
    if after is not None and (not isinstance(after, tuple) or len(after) != 2
                              or any(type(v) is not int for v in after)):
        raise ValueError("invalid position")
    selected = []
    seen = set()
    for row in rows:
        if row["tenant"] != tenant:
            continue
        key = (row["timestamp"], row["id"])
        if any(type(v) is not int for v in key) or key in seen:
            raise ValueError("non-unique or invalid ordering key")
        seen.add(key)
        if after is None or key > after:
            selected.append(key)
    selected.sort()
    window = selected[:limit]
    return {"items": window, "next": window[-1] if len(selected) > limit else None}
