# These tests pass the time in as a plain number (now=0, now=0.5, ...).
# No real clock and no waiting, so they are fast and always give the same result.

from bucket import TokenBucket


def test_blocks_when_empty():
    # 3 tokens: three calls get through, the fourth finds an empty bucket.
    b = TokenBucket(capacity=3, refill_per_second=1)
    assert b.allow(now=0) is True
    assert b.allow(now=0) is True
    assert b.allow(now=0) is True
    assert b.allow(now=0) is False


def test_refills_over_time():
    # After half a second there is only half a token, which is not enough.
    # After a full second there is a whole token again.
    b = TokenBucket(capacity=1, refill_per_second=1)
    assert b.allow(now=0) is True
    assert b.allow(now=0.5) is False
    assert b.allow(now=1) is True


def test_never_goes_over_capacity():
    # A long wait must not save up extra tokens: 2 is still the maximum.
    b = TokenBucket(capacity=2, refill_per_second=1)
    assert b.allow(now=100) is True
    assert b.allow(now=100) is True
    assert b.allow(now=100) is False
