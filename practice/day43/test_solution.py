def test_dedupe(sol):
    c = [("a", "1"), ("b", "1"), ("a", "1")]
    assert sol.dedupe_tool_calls(c) == [("a", "1"), ("b", "1")]
    assert sol.dedupe_tool_calls([]) == []


def test_bucket(sol):
    assert sol.token_bucket([0, 0, 0, 1], 1, 2) == [True, True, False, True]
    assert sol.token_bucket([], 1, 1) == []


def test_run(sol):
    assert sol.longest_success_run([True, True, False, True]) == 2
    assert sol.longest_success_run([]) == 0
