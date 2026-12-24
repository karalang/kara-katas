#!/usr/bin/env python3
# LeetCode #2323 bench -- Python: the star arm (sort both arrays,
# pair in order, largest ceil(job / worker) over the zip) on
# 20000 random cases from the LCG: 20..49 jobs of 1..1000 and as
# many workers of 1..100, drawn jobs first.


def minimum_time(jobs, workers):
    return max(
        (-(-job // worker) for job, worker in zip(sorted(jobs), sorted(workers))),
        default=0,
    )


def next_random(seed):
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed, seed // 65536


def main():
    seed = 2323
    check = 0
    for _ in range(20000):
        seed, r = next_random(seed)
        n = 20 + r % 30
        jobs = []
        workers = []
        for _ in range(n):
            seed, r = next_random(seed)
            jobs.append(1 + r % 1000)
        for _ in range(n):
            seed, r = next_random(seed)
            workers.append(1 + r % 100)
        got = minimum_time(jobs, workers)
        check = (check * 131 + got) % 1000000007
    print(f"20000 random cases: checksum {check}")


if __name__ == "__main__":
    main()
