def test_count_words(sol):
    assert sol.count_words("A b a") == {"a": 2, "b": 1}
    assert sol.count_words("") == {}


def test_first_error_index(sol):
    assert sol.first_error_index([200, 301, 404, 500]) == 2
    assert sol.first_error_index([200]) == -1


def test_sum_tokens(sol):
    assert sol.sum_tokens([{"tokens": 5}, {}, {"tokens": 2}]) == 7
    assert sol.sum_tokens([]) == 0
