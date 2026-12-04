def valid_page(items, continuation, limit):
    if type(limit) is not int or not 1<=limit<=100 or len(items)>limit:
        return False
    if any(type(x) is not int for x in items):
        return False
    if any(a>=b for a,b in zip(items,items[1:])):
        return False
    return continuation is None or (bool(items) and type(continuation) is int and continuation==items[-1])

if __name__=="__main__":
    assert valid_page([1,2],2,2)
    assert valid_page([],None,2)
    assert not valid_page([2,1],1,2)
    assert not valid_page([1,1],1,2)
    assert not valid_page([],1,2)
    assert not valid_page([1,2],3,2)
    print("6 checks passed")
