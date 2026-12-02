# LeetCode #3018: Maximum Number of Removal Queries That Can Be
# Processed I -- the bench twin of queries.kara: best[i][j], the most
# queries answered with nums[i..=j] left, each from one more value on
# either side, and the last value left answering one more.


def maximum_processable_queries(nums, queries):
    n, m = len(nums), len(queries)

    def answers(done, value):
        return done + 1 if done < m and value >= queries[done] else done

    best = [[0] * n for _ in range(n)]
    for i in range(n):
        for j in range(n - 1, i - 1, -1):
            here = 0
            if i > 0:
                here = max(here, answers(best[i - 1][j], nums[i - 1]))
            if j + 1 < n:
                here = max(here, answers(best[i][j + 1], nums[j + 1]))
            best[i][j] = here
    return max(answers(best[i][i], nums[i]) for i in range(n))


def main():
    count, n, rounds = 20, 1000, 5
    seed = 3018
    cases = []
    for _ in range(count):
        nums = []
        for _ in range(n):
            seed = (seed * 1103515245 + 12345) % 2147483648
            nums.append(1 + (seed // 65536) % 1000)
        queries = []
        for _ in range(n):
            seed = (seed * 1103515245 + 12345) % 2147483648
            queries.append(1 + (seed // 65536) % 1000)
        cases.append((nums, queries))
    check = 0
    for rnd in range(rounds):
        for nums, queries in cases:
            check = (check * 31 + maximum_processable_queries(nums, queries) + rnd) % 1000000007
    print(f"{count} cases of {n} values and {n} queries, {rounds} rounds: checksum {check}")


main()
