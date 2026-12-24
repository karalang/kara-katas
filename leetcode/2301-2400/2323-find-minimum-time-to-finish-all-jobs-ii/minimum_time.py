#!/usr/bin/env python3
# LeetCode #2323: Find Minimum Time to Finish All Jobs II --
# Python mirror of the star arm: sort both arrays, pair them in
# order (longest job to fastest worker), and take the largest
# ceil(job / worker) over the zip.


def minimum_time(jobs, workers):
    return max(
        (-(-job // worker) for job, worker in zip(sorted(jobs), sorted(workers))),
        default=0,
    )


def next_random(seed):
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed, seed // 65536


def random_case(seed):
    # one random case: 1..7 jobs of 1..100 and as many workers of
    # 1..20, drawn jobs first, then workers
    seed, r = next_random(seed)
    n = 1 + r % 7
    jobs = []
    workers = []
    for _ in range(n):
        seed, r = next_random(seed)
        jobs.append(1 + r % 100)
    for _ in range(n):
        seed, r = next_random(seed)
        workers.append(1 + r % 20)
    return seed, jobs, workers


def main():
    shown = [
        minimum_time([5, 2, 4], [1, 7, 5]),
        minimum_time([3, 18, 15, 9], [6, 5, 1, 3]),
        minimum_time([3, 2, 4], [1, 3, 2]),
        minimum_time([5, 3, 4], [1, 2, 4]),
        minimum_time([1], [1]),
        minimum_time([10], [3]),
        minimum_time([1, 1, 1], [1, 1, 1]),
        minimum_time([100, 1], [1, 100]),
        minimum_time([6, 6], [2, 3]),
        minimum_time([7, 7, 7], [7, 7, 7]),
        minimum_time([], []),
        minimum_time([9, 8], [3, 4]),
    ]
    print(" ".join(str(v) for v in shown))
    # the big line: n in 1..7, shift in 0..49, jobs and workers
    # from two interleaved arithmetic recipes -- 350 combos
    check = 0
    total = 0
    for n in range(1, 8):
        for shift in range(50):
            jobs = [(i * 37 + shift * 11) % 50 + 1 for i in range(n)]
            workers = [(i * 23 + shift * 7) % 20 + 1 for i in range(n)]
            got = minimum_time(jobs, workers)
            total += got
            check = (check * 131 + got) % 1000000007
    print(f"big sweep: 350 combos, total {total}, checksum {check}")
    seed = 2323
    check = 0
    total = 0
    for _ in range(2000):
        seed, jobs, workers = random_case(seed)
        got = minimum_time(jobs, workers)
        total += got
        check = (check * 131 + got) % 1000000007
    print(f"2000 random cases: total {total}, checksum {check}")


if __name__ == "__main__":
    main()
