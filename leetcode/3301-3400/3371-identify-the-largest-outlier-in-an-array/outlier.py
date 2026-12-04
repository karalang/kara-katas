# LeetCode #3371 -- the ★ arm in Python: with S the sum of all the
# values, a value x can be the outlier exactly when the rest, S - x, is
# twice another value, the sum of the special ones; the values counted
# in a map, each x tried, and the largest that works kept.


def get_largest_outlier(nums):
    total = sum(nums)
    counts = {}
    for x in nums:
        counts[x] = counts.get(x, 0) + 1
    best = None
    for x in nums:
        rest = total - x
        if rest % 2 != 0:
            continue
        half = rest // 2
        need = 2 if half == x else 1
        if counts.get(half, 0) >= need and (best is None or x > best):
            best = x
    return best


# ---- the harness: the same in every arm --------------------------------

def next_random(seed):
    seed[0] = (seed[0] * 1103515245 + 12345) % 2147483648
    return seed[0] // 65536


def planted(seed, n, top):
    # n - 2 special values in pairs v and -v, one left over when odd,
    # their sum, and an outlier, all from -top to top, shuffled
    values = []
    for _ in range((n - 2) // 2):
        v = next_random(seed) % (2 * top + 1) - top
        values += [v, -v]
    if (n - 2) % 2 == 1:
        values.append(next_random(seed) % (2 * top + 1) - top)
    values.append(sum(values))
    outlier = next_random(seed) % (2 * top + 1) - top
    values.append(outlier)
    for i in range(n - 1, 0, -1):
        j = next_random(seed) % (i + 1)
        values[i], values[j] = values[j], values[i]
    return values, outlier


def main():
    # LeetCode's three examples and three more: the smallest array, an
    # outlier equal to the sum, and every value the same but one
    examples = [[2, 3, 5, 10], [-2, -1, -3, -6, 4], [1, 1, 1, 1, 1, 5, 5], [1, 1, 9], [3, 3, 6, 6], [0, 0, 0, 0, -7]]
    print(f"[{', '.join(str(get_largest_outlier(e)) for e in examples)}]")
    # 10^5 values, the constraints' most, from -1000 to 1000: specials in
    # pairs with a planted outlier; the same with an odd count of
    # specials; and 0s with one -1000, the outlier
    seed = [3371]
    n = 100000
    a, _ = planted(seed, n, 1000)
    b, _ = planted(seed, n - 1, 1000)
    big = [
        get_largest_outlier(a),
        get_largest_outlier(b),
        get_largest_outlier([0] * (n - 1) + [-1000]),
    ]
    print(f"[{', '.join(str(x) for x in big)}]")
    # 2000 random arrays of 3 to 30 values with a planted outlier, values
    # from -top to top, a top of 0 to 20
    total = 0
    check = 0
    for _ in range(2000):
        n = 3 + next_random(seed) % 28
        top = next_random(seed) % 21
        nums, _ = planted(seed, n, top)
        got = get_largest_outlier(nums)
        total += got
        check = (check * 31 + got + 1000) % 1000000007
    print(f"2000 random arrays: sum {total}, checksum {check}")


main()
