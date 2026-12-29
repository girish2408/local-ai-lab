# Think of a barber shop:
#   job    = a customer who wants a haircut
#   seats  = the number of barber chairs
#   answer = the finished haircut
#
# Many customers can walk in at once, but only `seats` of them can sit down.
# The others wait. When a chair becomes free, the next customer sits down.
# Nobody waits for a whole group to finish: one free chair is enough.

import asyncio


async def run_all(jobs, seats):
    # JOB: run every job, but never more than `seats` at the same time.
    #      Give back a list of answers, in the same order as the jobs.
    #
    # jobs  = a list of functions. Calling one gives a coroutine: await job()
    # seats = how many jobs may run at the same time
    #
    # 1. Set up the shop with the right number of chairs.
    chairs = asyncio.Semaphore(seats)

    # 2. Describe what one customer does: wait for a free chair, sit down,
    #    run the job, leave the chair, and give back the answer.
    async def customer(job):
        async with chairs:
            return await job()

    # 3. Let all the customers into the shop together.
    customers = [customer(job) for job in jobs]

    # 4. Wait until everyone is finished.
    answers = await asyncio.gather(*customers)

    # 5. Return the answers in the order of the jobs, not the order they finished.
    return answers
