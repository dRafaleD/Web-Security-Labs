def validate(cursor, tenant, revision):
    if not isinstance(cursor,dict) or set(cursor)!={"tenant","revision","position"}:
        return False
    return (type(cursor["revision"]) is int and type(revision) is int
            and type(cursor["position"]) is int and cursor["position"]>=0
            and cursor["tenant"]==tenant and cursor["revision"]==revision)

if __name__=="__main__":
    c={"tenant":"a","revision":2,"position":0}
    assert validate(c,"a",2)
    assert not validate(c,"b",2)
    assert not validate(c,"a",3)
    assert not validate(dict(c,position=True),"a",2)
    print("4 checks passed")
