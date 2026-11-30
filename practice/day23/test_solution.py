def test_chunk(sol):
    assert sol.chunk([1, 2, 3, 4, 5], 2) == [[1, 2], [3, 4], [5]]

def test_wf(sol):
    assert sol.word_freq("A a b") == {"a": 2, "b": 1}

def test_backoff(sol):
    assert sol.backoff_delays(4, 1, 5) == [1, 2, 4, 5]
