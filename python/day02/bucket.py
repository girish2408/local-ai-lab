# A token bucket is a bucket of coins:
#   each call costs 1 coin (a "token")
#   the bucket slowly refills over time, but it can never overflow
#   no coin left = the call is blocked


class TokenBucket:
    def __init__(self, capacity, refill_per_second):
        self.capacity = capacity  # the most tokens the bucket can hold
        self.refill_per_second = refill_per_second  # tokens added each second
        self.tokens = capacity  # tokens in the bucket now: it starts full
        self.last = 0  # the time of the last call to allow(), in seconds

    def allow(self, now):
        # JOB: say whether a call at time `now` (in seconds) may go through.
        #
        # 1. Work out how much time has passed since the last call.
        elapsed = now - self.last

        # 2. Add the tokens that were refilled during that time.
        self.tokens = self.tokens + elapsed * self.refill_per_second

        # 3. Cap the tokens: never more than the capacity.
        self.tokens = min(self.tokens, self.capacity)

        # 4. Save the time, so the next call knows when this one happened.
        self.last = now

        # 5. If there is at least 1 token, take 1 away and return True.
        if self.tokens >= 1:
            self.tokens = self.tokens - 1
            return True

        # 6. Otherwise, return False.
        return False
