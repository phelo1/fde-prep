def test_dedupe_by_key(sol):
    assert sol.dedupe_by_key([{"id": 1, "v": "a"}, {"id": 1, "v": "b"}, {"id": 2}], "id") == [{"id": 1, "v": "a"}, {"id": 2}]


def test_paginate_all(sol):
    pages = {None: ([1, 2], "x"), "x": ([3], None)}
    assert sol.paginate_all(lambda c: pages[c]) == [1, 2, 3]


def test_p_success(sol):
    assert sol.p_success([True, False, True, True]) == 0.75
    assert sol.p_success([]) == 0.0
