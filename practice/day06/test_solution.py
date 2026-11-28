import pytest


def test_paginate_follows_cursor_and_caps_pages(sol):
    pages = {None: {"items": [1, 2], "next": "a"}, "a": {"items": [3], "next": "b"}, "b": {"items": [4]}}
    assert list(sol.paginate(pages.__getitem__)) == [1, 2, 3, 4]
    assert list(sol.paginate(pages.__getitem__, max_pages=2)) == [1, 2, 3]


def test_paginate_detects_loop(sol):
    pages = {None: {"items": [1], "next": "a"}, "a": {"items": [2], "next": "b"}, "b": {"items": [3], "next": "a"}}
    with pytest.raises(sol.PaginationLoop):
        list(sol.paginate(pages.__getitem__))


def test_token_bucket_with_fake_clock(sol):
    now = [0.0]
    b = sol.TokenBucket(rate=2, capacity=4, clock=lambda: now[0])
    assert all(b.try_acquire() for _ in range(4))
    assert not b.try_acquire()
    assert b.wait_time(3) == pytest.approx(1.5)
    now[0] = 1.0
    assert b.try_acquire(2) and not b.try_acquire()
    now[0] = 100
    assert b.wait_time(4) == 0  # capped at capacity, not 200 tokens
    with pytest.raises(ValueError):
        b.try_acquire(5)


def test_offset_paginator_survives_head_inserts(sol):
    data = [{"id": i} for i in range(10, 0, -1)]  # newest first

    def fetch(offset, limit):
        if offset == 3:                           # two new items arrive mid-crawl
            data[:0] = [{"id": 12}, {"id": 11}]
        return {"items": data[offset:offset + limit], "total": len(data)}
    got = [it["id"] for it in sol.paginate_offset(fetch, limit=3)]
    assert len(got) == len(set(got))
    assert set(range(1, 11)) <= set(got)
