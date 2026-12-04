# LeetCode #3371 -- the bench in Python, the ★ arm: with S the sum of all the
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


# ---- the bench ---------------------------------------------------------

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
    # 10^5 values from -1000 to 1000, the constraints' most, with an
    # outlier planted, drawn once; then 240 rounds, the r-th swapping two
    # places and answering again
    seed = [3371]
    n = 100000
    nums, _ = planted(seed, n, 1000)
    total = 0
    check = 0
    for r in range(240):
        i = r * 7919 % n
        j = r * 104729 % n
        nums[i], nums[j] = nums[j], nums[i]
        got = get_largest_outlier(nums)
        total += got
        check = (check * 31 + got + 1000) % 1000000007
    print(f"240 rounds over 100000 values: sum {total}, checksum {check}")


main()
