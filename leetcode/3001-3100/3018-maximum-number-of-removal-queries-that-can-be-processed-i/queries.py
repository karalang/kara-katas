# LeetCode #3018 -- the ★ arm's mirror: best[i][j], the most queries
# answered with nums[i..=j] left, each from one more value on either side.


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
    first = maximum_processable_queries([1, 2, 3, 4, 5], [1, 2, 3, 4, 6])
    second = maximum_processable_queries([2, 3, 2], [2, 2, 3])
    third = maximum_processable_queries([3, 4, 3], [4, 3, 2])
    print(f"{first} {second} {third}")
    high = [1000000000] * 1000
    ones = [1] * 1000
    rising = list(range(1, 1001))
    halves = [500] * 1000
    print(f"{maximum_processable_queries(high, ones)} {maximum_processable_queries(rising, halves)}")
    seed = 3018

    def nr():
        nonlocal seed
        seed = (seed * 1103515245 + 12345) % 2147483648
        return seed // 65536

    total = 0
    check = 0
    for _ in range(2000):
        n = 1 + nr() % 40
        m = 1 + nr() % 40
        top = [3, 10, 1000][nr() % 3]
        nums = [1 + nr() % top for _ in range(n)]
        queries = [1 + nr() % top for _ in range(m)]
        done = maximum_processable_queries(nums, queries)
        total += done
        check = (check * 31 + done) % 1000000007
    print(f"2000 random cases: {total} queries, checksum {check}")


main()
