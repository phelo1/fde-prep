import pytest

PASSAGES = {
    1: "The spouses must have lived apart for a period amounting to at least two years during the previous three years.",
    2: "The court shall have regard to the income, earning capacity, property and other financial resources.",
}


def test_clean_answer_is_faithful(sol):
    ans = ('Spouses must have lived apart for "at least two years" [1]. The court looks at income and '
           'earning capacity [2]. Not legal advice.')
    out = sol.check_citations(ans, PASSAGES)
    assert out["sentences"] == 3 and out["rate"] == 1.0 and out["issues"] == []


def test_each_defect_type(sol):
    ans = ("Spouses must have lived apart for five years [1]. "        # number? 'five' is a word, ok
           'They must be apart "at least four years" [1]. '              # misquote
           "Apart for 3 years in the previous 4 years [1]. "             # numbers not in passage
           "The court also considers conduct [7]. "                     # dangling
           "Maintenance is always awarded to the lower earner.")         # no citation
    issues = sol.check_citations(ans, PASSAGES)["issues"]
    types = [(i, t) for i, t, _ in issues]
    assert (1, "quote_not_found") in types
    assert (2, "number_not_found") in types
    assert (3, "dangling") in types
    assert (4, "no_citation") in types
    assert not any(i == 0 for i, _ in types)


def test_split_ignores_marker_after_period(sol):
    assert sol.split_sentences("One two. [1] Three four? Five") == ["One two. [1]", "Three four?", "Five"]


def test_paired_bootstrap(sol):
    a = [0, 1, 0, 1, 0, 1, 0, 1, 0, 1] * 6
    b_better = [1] * 60
    r = sol.paired_bootstrap(a, b_better, n_boot=500, seed=1)
    assert r["mean_diff"] == 0.5 and r["ci95"][0] > 0 and r["p_b_not_better"] == 0
    noisy = a[1:] + a[:1]
    r2 = sol.paired_bootstrap(a, noisy, n_boot=500, seed=1)
    assert r2["ci95"][0] < 0 < r2["ci95"][1]
    assert sol.paired_bootstrap(a, noisy, n_boot=500, seed=1) == r2  # reproducible
    with pytest.raises(ValueError):
        sol.paired_bootstrap([1], [1, 2])
