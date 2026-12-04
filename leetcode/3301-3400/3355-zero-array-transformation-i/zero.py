# LeetCode #3355 -- the ★ arm in Python: a difference array marks where
# each query's range begins and ends, its running sum is how many
# queries reach each place, and every place needs at least its value.


def is_zero_array(nums, queries):
    n = len(nums)
    delta = [0] * (n + 1)
    for l, r in queries:
        delta[l] += 1
        delta[r + 1] -= 1
    reach = 0
    for i in range(n):
        reach += delta[i]
        if reach < nums[i]:
            return False
    return True


# ---- the harness: the same in every arm --------------------------------

def next_random(seed):
    seed[0] = (seed[0] * 1103515245 + 12345) % 2147483648
    return seed[0] // 65536


def random_queries(seed, n, count):
    queries = []
    for _ in range(count):
        a = next_random(seed) % n
        b = next_random(seed) % n
        queries.append([min(a, b), max(a, b)])
    return queries


def show(flags):
    return "[" + ", ".join("true" if f else "false" for f in flags) + "]"


def main():
    # LeetCode's two examples and five more: a lone 0, a 2 met by two
    # queries, 1 2 1 met exactly, a 2 above its place's reach, and a place
    # no query reaches
    examples = [
        ([1, 0, 1], [[0, 2]]),
        ([4, 3, 2, 1], [[1, 3], [0, 2]]),
        ([0], [[0, 0]]),
        ([2], [[0, 0], [0, 0]]),
        ([1, 2, 1], [[0, 1], [1, 2]]),
        ([2, 2, 1], [[0, 1], [1, 2]]),
        ([1, 2, 1], [[0, 1], [0, 1]]),
    ]
    print(show(is_zero_array(nums, queries) for nums, queries in examples))
    # 10^5 values and 10^5 queries, the constraints' most: all 1s under
    # one query over everything and 99999 over one place each; random
    # ranges with each value its place's reach, then one place raised by
    # 1; and values to 5 under random ranges
    seed = [3355]
    n = 100000
    ones = [1] * n
    whole = [[0, n - 1]] + [[i, i] for i in range(1, n)]
    ranges = random_queries(seed, n, n)
    delta = [0] * (n + 1)
    for l, r in ranges:
        delta[l] += 1
        delta[r + 1] -= 1
    exact = []
    reach = 0
    for i in range(n):
        reach += delta[i]
        exact.append(reach)
    over = exact[:]
    over[next_random(seed) % n] += 1
    small = [next_random(seed) % 6 for _ in range(n)]
    big = [is_zero_array(ones, whole), is_zero_array(exact, ranges), is_zero_array(over, ranges), is_zero_array(small, ranges)]
    print(show(big))
    # 2000 random arrays of 1 to 30 values from 0 to a top of 0 to 4,
    # each with 1 to 20 random ranges
    trues = 0
    check = 0
    for _ in range(2000):
        n = 1 + next_random(seed) % 30
        top = next_random(seed) % 5
        nums = [next_random(seed) % (top + 1) for _ in range(n)]
        queries = random_queries(seed, n, 1 + next_random(seed) % 20)
        got = 1 if is_zero_array(nums, queries) else 0
        trues += got
        check = (check * 31 + got + 1) % 1000000007
    print(f"2000 random arrays: {trues} true, checksum {check}")


main()
