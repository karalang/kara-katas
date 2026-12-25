#!/usr/bin/env python3
# LeetCode #3551: Minimum Swaps to
# Sort by Digit Sum -- Python mirror
# of the star arm: sort pairs, map
# destinations, count cycles. Each
# value becomes the pair (digit sum,
# value); sorting the pairs puts them
# in target order, digit sum first
# and the value itself breaking ties.
# A dict from each value to its index
# in that sorted order says where the
# element now at position i belongs,
# so following those destinations
# walks the cycles of the permutation
# that sorts the array; the answer is
# n minus the number of cycles.
# Output is byte-identical to the
# Kara arms.


def digit_sum(x):
    total = 0
    while x > 0:
        total += x % 10
        x //= 10
    return total


def min_swaps(nums):
    pairs = sorted((digit_sum(v), v)
                   for v in nums)
    dest = {v: i for i, (_ds, v)
            in enumerate(pairs)}
    visited = [False] * len(nums)
    cycles = 0
    for i in range(len(nums)):
        if not visited[i]:
            cycles += 1
            j = i
            while not visited[j]:
                visited[j] = True
                j = dest[nums[j]]
    return len(nums) - cycles


def next_random(seed):
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed, seed // 65536


def random_case(seed):
    seed, draw = next_random(seed)
    n = 1 + draw % 7
    pool = [100, 1000, 1000000000, 10, 2,
            20, 200, 11, 3, 30, 300, 12,
            21, 18, 81, 90, 9, 37, 73, 46]
    i = len(pool) - 1
    while i >= 1:
        seed, draw = next_random(seed)
        j = draw % (i + 1)
        pool[i], pool[j] = pool[j], pool[i]
        i -= 1
    return seed, pool[:n]


def fold_check(check, got):
    return (check * 131 + got + 1) % 1000000007


def main():
    cases = [
        [37, 100],
        [22, 14, 33, 7],
        [18, 43, 34, 16],
        [1],
        [1000000000],
        [100, 37],
        [10, 2, 100],
        [9, 18, 27, 36],
        [36, 27, 18, 9],
        [90, 81, 72, 63, 54],
        [5, 4, 3, 2, 1],
        [2, 3, 4, 5, 1],
        [19, 28, 37, 46, 55],
        [55, 46, 37, 28, 19],
        [100, 20, 3],
        [3, 20, 100],
        [999999999, 1],
        [123456789, 987654321],
        [987654321, 123456789],
    ]
    shown = [min_swaps(c) for c in cases]
    print(" ".join(str(x) for x in shown))
    big = 0
    five = [9, 18, 81, 90, 100]
    for a in range(5):
        for b in range(5):
            for c in range(5):
                for d in range(5):
                    for e in range(5):
                        if len({a, b, c, d, e}) == 5:
                            nums = [five[a], five[b],
                                    five[c], five[d],
                                    five[e]]
                            big = fold_check(
                                big, min_swaps(nums))
    seven = [100, 2, 11, 20, 3, 12, 30]
    for k in range(7):
        nums = [seven[(i + k) % 7]
                for i in range(7)]
        big = fold_check(big, min_swaps(nums))
    big = fold_check(big,
                     min_swaps(seven[::-1]))
    for i in range(7):
        for j in range(i + 1, 7):
            nums = seven[:]
            nums[i], nums[j] = nums[j], nums[i]
            big = fold_check(big, min_swaps(nums))
    print(f"big case: checksum {big}")
    seed = 3551
    check = 0
    for _case in range(1000):
        seed, nums = random_case(seed)
        check = fold_check(check, min_swaps(nums))
    print(f"1000 random cases: checksum {check}")


if __name__ == "__main__":
    main()
