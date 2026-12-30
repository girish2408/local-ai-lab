def count_pairs(tokens):
    """How many times does each pair of neighbours appear?"""
    counts = {}
    # zip lines up each token with the one after it:
    #   h a h a  ->  (h, a), (a, h), (h, a)
    for pair in zip(tokens, tokens[1:]):
        counts[pair] = counts.get(pair, 0) + 1  # first time seen: start from 0
    return counts


def merge(tokens, pair):
    """Glue every copy of this pair into one token."""
    result = []
    i = 0  # where we are in the list
    while i < len(tokens):
        # Look at this token and the next one. Are they the pair?
        if tuple(tokens[i : i + 2]) == pair:
            result.append(pair[0] + pair[1])  # glue them: "h" + "a" = "ha"
            i += 2  # jump over both, so no letter is used twice
        else:
            result.append(tokens[i])  # not the pair: keep the token as it is
            i += 1
    return result
