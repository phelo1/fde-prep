def test_bucket(sol):
    b = sol.TokenBucket(1, 2, 0)
    assert [b.allow(0), b.allow(0), b.allow(0)] == [True, True, False]
    assert b.allow(1) is True
    assert b.allow(1) is False


def test_paginate(sol):
    pages = {None: ([1, 2], "a"), "a": ([3], "b"), "b": ([], None)}
    assert list(sol.paginate(lambda c: pages[c])) == [1, 2, 3]


def test_chunk(sol):
    assert list(sol.chunk(range(5), 2)) == [[0, 1], [2, 3], [4]]
