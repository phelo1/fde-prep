import pytest


def test_chunk(sol):
    assert sol.chunk_text("abcdefgh", 4, 2) == ["abcd", "cdef", "efgh"]
    assert sol.chunk_text("abc", 5, 1) == ["abc"]
    with pytest.raises(ValueError):
        sol.chunk_text("abc", 2, 2)


def test_count_by(sol):
    assert sol.count_by(["a", "bb", "c"], len) == {1: 2, 2: 1}


def test_err(sol):
    assert sol.error_rate_window([True, False, False, True], 2) == 0.5
    assert sol.error_rate_window([], 3) == 0.0
