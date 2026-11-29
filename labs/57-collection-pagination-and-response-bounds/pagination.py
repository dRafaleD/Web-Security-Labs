def page(rows, viewer, offset=0, limit=10):
    if type(offset) is not int or type(limit) is not int or offset < 0 or not 1 <= limit <= 50:
        raise ValueError("invalid pagination")
    authorized = sorted((r for r in rows if r["owner"] == viewer),
                        key=lambda r: r["id"])
    return {"total": len(authorized), "items": [
        {"id": r["id"], "title": r["title"]} for r in authorized[offset:offset+limit]
    ]}

if __name__ == "__main__":
    rows = [{"id": i, "owner": owner, "title": str(i), "internal": "synthetic"}
            for i, owner in [(3, "a"), (2, "b"), (1, "a")]]
    assert page(rows, "a", 0, 1) == {"total": 2, "items": [{"id": 1, "title": "1"}]}
    assert page(rows, "a", 1, 1)["items"] == [{"id": 3, "title": "3"}]
    assert page(rows, "c") == {"total": 0, "items": []}
    assert page(rows, "a", 99)["items"] == []
    try:
        page(rows, "a", 0, 51)
    except ValueError:
        pass
    else:
        raise AssertionError("limit accepted")
    print("5 cases passed")
