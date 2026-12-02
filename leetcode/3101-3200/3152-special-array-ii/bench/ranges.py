# LeetCode #3152 -- the ★ arm's mirror: the adjacent pairs that share a
# parity counted by prefix, and a query asks whether the count over its
# pairs is 0.


def is_array_special(nums, queries):
    n = len(nums)
    bad = [0] * n
    for i in range(1, n):
        bad[i] = bad[i - 1] + (1 if nums[i] % 2 == nums[i - 1] % 2 else 0)
    return [bad[q[1]] == bad[q[0]] for q in queries]


seed = 3152


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


def draw(top):
    a = next_random()
    b = next_random()
    return (a * 32768 + b) % top


def main():
    cases = []
    for breaks in [10, 100, 1000, 10000]:
        nums = []
        for i in range(100000):
            v = 1 + draw(100000)
            if i > 0 and (v % 2 != nums[i - 1] % 2) != (draw(breaks) != 0):
                v = v - 1 if v > 1 else 2
            nums.append(v)
        queries = []
        for _ in range(100000):
            start = draw(100000)
            queries.append([start, min(start + draw(1000), 99999)])
        cases.append((nums, queries))
    special = 0
    check = 0
    for _ in range(25):
        for nums, queries in cases:
            for i, a in enumerate(is_array_special(nums, queries)):
                if a:
                    special += 1
                    check = (check * 31 + i) % 1000000007
    print(f"4 arrays of 100000 values with 100000 queries, 25 rounds: {special} special, checksum {check}")


main()
