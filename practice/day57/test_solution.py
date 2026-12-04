def test_batch(sol):
    assert sol.batch_by_size(["aa", "bb", "cc"], 2, 10) == [["aa", "bb"], ["cc"]]
    assert sol.batch_by_size(["aaaa", "bb", "cc"], 5, 5) == [["aaaa"], ["bb", "cc"]]
    assert sol.batch_by_size(["toolongitem"], 3, 4) == [["toolongitem"]]
    assert sol.batch_by_size([], 2, 5) == []


def test_dup(sol):
    assert sol.first_duplicate([1, 2, 3, 2, 1]) == 2
    assert sol.first_duplicate([1, 2]) is None


def test_ewma(sol):
    assert sol.ewma_alert([0, 0, 10, 10], 0.5, 4) == 2
    assert sol.ewma_alert([1, 1], 0.5, 5) == -1
