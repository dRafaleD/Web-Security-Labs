def cursor_position(cursor, tenant, query_id, now):
    if not isinstance(cursor, dict) or set(cursor) != {"tenant","query","after","expires"}:
        return None
    if type(cursor["after"]) is not int or cursor["after"] < 0:
        return None
    if type(cursor["expires"]) is not int or type(now) is not int:
        return None
    if cursor["tenant"] != tenant or cursor["query"] != query_id or now >= cursor["expires"]:
        return None
    return cursor["after"]
