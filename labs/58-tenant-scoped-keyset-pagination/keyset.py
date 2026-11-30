def page(rows, viewer, limit=2, cursor=None):
    if type(limit) is not int or not 1 <= limit <= 50:
        raise ValueError("invalid page size")
    after = -1
    if cursor is not None:
        if (not isinstance(cursor,tuple) or len(cursor)!=2 or cursor[0]!=viewer
                or type(cursor[1]) is not int or cursor[1]<0):
            raise ValueError("invalid cursor scope or position")
        after = cursor[1]
    own = [r for r in rows if r["owner"]==viewer]
    ids = [r["id"] for r in own]
    if any(type(i) is not int or i < 0 for i in ids) or len(ids)!=len(set(ids)):
        raise ValueError("invalid keyset")
    eligible = sorted((r for r in own if r["id"]>after),key=lambda r:r["id"])
    items = [{"id":r["id"],"title":r["title"]} for r in eligible[:limit]]
    return items, (viewer,items[-1]["id"]) if len(eligible)>limit else None

if __name__ == "__main__":
    rows=[{"id":i,"owner":"A","title":str(i)} for i in (1,3,5)]
    print(page(rows,"A"))
