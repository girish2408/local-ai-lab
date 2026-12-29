# asyncio.run(...) starts async code from a normal test function.
# The jobs only sleep for a tiny moment, so the tests are fast.

import asyncio

from seats import run_all


class Shop:
    # Makes jobs, and counts how many of them are running at the same time.

    def __init__(self):
        self.running = 0  # jobs running right now
        self.most = 0  # the highest number we ever saw running together

    def make_job(self, number, seconds=0.01):
        async def job():
            self.running += 1  # the customer sits down
            self.most = max(self.most, self.running)
            await asyncio.sleep(seconds)  # the haircut
            self.running -= 1  # the customer leaves
            return number * 10  # job 0 gives 0, job 1 gives 10, ...

        return job


def test_three_seats_are_all_used_but_never_more():
    # 10 customers, 3 chairs.
    # More than 3 means the limit is broken. Fewer than 3 means empty chairs.
    shop = Shop()
    jobs = [shop.make_job(n) for n in range(10)]
    asyncio.run(run_all(jobs, seats=3))
    assert shop.most == 3


def test_answers_are_in_the_same_order_as_the_jobs():
    # The first jobs are the slowest, so jobs do not finish in order.
    # The answers must still come back in the order of the jobs.
    shop = Shop()
    jobs = [shop.make_job(n, seconds=(10 - n) * 0.01) for n in range(10)]
    answers = asyncio.run(run_all(jobs, seats=3))
    assert answers == [0, 10, 20, 30, 40, 50, 60, 70, 80, 90]


def test_one_seat_runs_one_job_at_a_time():
    # 1 chair: every customer waits for the one before to finish.
    shop = Shop()
    jobs = [shop.make_job(n) for n in range(5)]
    answers = asyncio.run(run_all(jobs, seats=1))
    assert shop.most == 1
    assert answers == [0, 10, 20, 30, 40]
