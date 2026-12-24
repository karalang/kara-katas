#!/usr/bin/env python3
# LeetCode #3476 bench -- Python: the star arm (sort
# the workers and the (skill, profit) pairs, sweep
# skill by skill, add the largest untaken profit for
# the additional worker) on 20 random cases of 100000
# workers and 100000 tasks from the LCG, skills in
# 1..1000 and profits in 1..1000000000, at the
# constraint maximum for both counts. The checksum
# folds in each answer.


def max_profit(workers, tasks):
    ws = sorted(workers)
    pairs = sorted(tasks, key=lambda p: (p[0], -p[1]))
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


def next_random(seed):
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed, seed // 65536


def main():
    seed = 3476
    check = 0
    for _case in range(20):
        workers = []
        for _i in range(100000):
            seed, r = next_random(seed)
            workers.append(1 + r % 1000)
        tasks = []
        for _i in range(100000):
            seed, r = next_random(seed)
            skill = 1 + r % 1000
            seed, r = next_random(seed)
            profit = 1 + r % 1000000000
            tasks.append((skill, profit))
        check = (check * 131 + max_profit(workers, tasks)) % 1000000007
    print(f"20 random cases: checksum {check}")


if __name__ == "__main__":
    main()
