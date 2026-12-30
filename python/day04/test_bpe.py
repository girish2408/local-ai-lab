from bpe import count_pairs, merge


def test_count_pairs():
    assert count_pairs(["h", "a", "h", "a"]) == {("h", "a"): 2, ("a", "h"): 1}


def test_merge():
    assert merge(["h", "a", "h", "a", "!"], ("h", "a")) == ["ha", "ha", "!"]


def test_merge_does_not_reuse_a_letter():
    assert merge(["a", "a", "a"], ("a", "a")) == ["aa", "a"]


def test_count_pairs_needs_two_tokens():
    # With no neighbours there are no pairs, and it must not crash.
    assert count_pairs([]) == {}
    assert count_pairs(["a"]) == {}


def test_merge_without_a_match_changes_nothing():
    # The last token has no neighbour, so this also checks the end of the list.
    assert merge(["a", "b", "a"], ("x", "y")) == ["a", "b", "a"]
