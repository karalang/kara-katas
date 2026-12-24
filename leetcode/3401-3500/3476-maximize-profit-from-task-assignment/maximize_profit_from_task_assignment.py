#!/usr/bin/env python3
# LeetCode #3476: Maximize Profit from Task
# Assignment -- Python mirror of the star arm: sort the
# workers and the (skill, profit) task pairs (skill
# ascending, profit descending within a skill), sweep
# skill by skill giving each group of workers that
# skill's largest profits, and add the largest untaken
# profit anywhere for the additional worker.


def max_profit(workers, tasks):
    ws = sorted(workers)
    pairs = sorted(((t[0], t[1]) for t in tasks),
                   key=lambda p: (p[0], -p[1]))
    total = 0
    best_rest = 0
    i = 0
    j = 0
    while i < len(pairs):
        skill = pairs[i][0]
        while j < len(ws) and ws[j] < skill:
            j += 1
        hands = 0
        while j + hands < len(ws) and ws[j + hands] == skill:
            hands += 1
        end = i
        while end < len(pairs) and pairs[end][0] == skill:
            end += 1
        taken = min(hands, end - i)
        for t in range(i, i + taken):
            total += pairs[t][1]
        if end - i > taken:
            best_rest = max(best_rest, pairs[i + taken][1])
        i = end
        j += hands
    return total + best_rest


def fold_check(check, got):
    return (check * 131 + got) % 1000000007


def next_random(seed):
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed, seed // 65536


def main():
    shown = [
        max_profit([1, 2, 3, 4, 5], [[1, 100], [2, 400], [3, 100], [3, 400]]),
        max_profit([10, 10000, 100000000], [[1, 100]]),
        max_profit([7], [[3, 3], [3, 3]]),
        max_profit([1], [[1, 5]]),
        max_profit([1, 1], [[1, 5], [1, 7], [1, 6]]),
        max_profit([2, 2], [[1, 10], [2, 3], [2, 4], [3, 9]]),
        max_profit([5], [[5, 1], [6, 100]]),
        max_profit([5, 6], [[5, 100], [5, 99], [6, 1]]),
        max_profit([1, 2, 3], [[4, 10], [5, 20]]),
        max_profit([1000000000], [[1000000000, 1000000000], [1, 1000000000]]),
        max_profit([7, 7], [[7, 3], [7, 3], [7, 3]]),
        max_profit([1, 2, 3, 4], [[2, 8], [3, 9]]),
        max_profit([3, 3, 3], [[3, 10], [3, 1]]),
        max_profit([1], [[2, 5], [3, 9], [4, 7]]),
        max_profit([3, 1, 2], [[3, 30], [1, 10], [2, 20], [1, 40]]),
        max_profit([2], [[2, 50], [2, 49], [3, 48]]),
        max_profit([2, 3], [[2, 50], [3, 49], [4, 48]]),
        max_profit([4, 4, 5], [[4, 10], [4, 20], [4, 30], [5, 40], [6, 50]]),
        max_profit([9], [[9, 1]]),
        max_profit([1, 1000000000], [[1000000000, 999999999], [1, 1], [2, 2]]),
    ]
    print(" ".join(str(x) for x in shown))
    # the big line: 300 workers and 300 tasks from fixed
    # formulas, skills in 1..50 and profits in
    # 1..1000000000, sized so the brute arm's enumeration
    # of the additional worker's task stays feasible.
    workers = [(i * 2654435761) % 50 + 1 for i in range(300)]
    tasks = [[(i * 40503) % 50 + 1,
              (i * 2246822519) % 1000000000 + 1]
             for i in range(300)]
    print(f"big case: {max_profit(workers, tasks)}")
    # 2000 random cases from the LCG, within the
    # constraints: worker and task counts in 1..12,
    # skills in 1..5 and profits in 1..20, drawn in that
    # order (counts, workers, then each task's skill and
    # profit), so matching, surplus workers and surplus
    # tasks are all common.
    seed = 3476
    check = 0
    for _ in range(2000):
        seed, r = next_random(seed)
        n = 1 + r % 12
        seed, r = next_random(seed)
        m = 1 + r % 12
        workers = []
        for _i in range(n):
            seed, r = next_random(seed)
            workers.append(1 + r % 5)
        tasks = []
        for _i in range(m):
            seed, r = next_random(seed)
            skill = 1 + r % 5
            seed, r = next_random(seed)
            profit = 1 + r % 20
            tasks.append([skill, profit])
        check = fold_check(check, max_profit(workers, tasks))
    print(f"2000 random cases: checksum {check}")


if __name__ == "__main__":
    main()
