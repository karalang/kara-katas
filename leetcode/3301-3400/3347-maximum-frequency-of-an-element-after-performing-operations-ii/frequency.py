# LeetCode #3347 -- the ★ arm in Python: sorted, and for each distinct
# value v the targets v - k, v and v + k tried, bisect counting the
# values in [x - k, x + k] and those equal to x.
from bisect import bisect_left, bisect_right


def max_frequency(nums, k, num_operations):
    s = sorted(nums)
    best = 0
    for i, v in enumerate(s):
        if i > 0 and s[i] == s[i - 1]:
            continue
        for x in (v - k, v, v + k):
            reach = bisect_right(s, x + k) - bisect_left(s, x - k)
            equal = bisect_right(s, x) - bisect_left(s, x)
            best = max(best, min(reach, equal + num_operations))
    return best


def next_random(seed):
    seed[0] = (seed[0] * 1103515245 + 12345) % 2147483648
    return seed[0] // 65536


def random_values(seed, n, top):
    out = []
    for _ in range(n):
        a = next_random(seed)
        b = next_random(seed)
        out.append(1 + (a * 32768 + b) % top)
    return out


def show(values):
    return "[" + ", ".join(str(v) for v in values) + "]"


def main():
    examples = [
        ([1, 4, 5], 1, 2),
        ([5, 11, 20, 20], 5, 1),
        ([7], 3, 1),
        ([1, 2, 2, 3], 5, 0),
        ([3, 3, 4, 4, 4], 0, 5),
        ([1, 1000000000, 500000000], 500000000, 3),
    ]
    print(show([max_frequency(*e) for e in examples]))
    seed = [3347]
    wide = random_values(seed, 100000, 1000000000)
    fewer = random_values(seed, 20000, 1000000000)
    narrow = random_values(seed, 100000, 50)
    print(show([
        max_frequency(wide, 1000000, 500),
        max_frequency(fewer, 1000000000, 20000),
        max_frequency(fewer, 0, 20000),
        max_frequency(narrow, 3, 20000),
    ]))
    total = 0
    check = 0
    for _ in range(2000):
        n = 1 + next_random(seed) % 40
        top = 1 + next_random(seed) % 9
        for _ in range(next_random(seed) % 9):
            top *= 10
        nums = random_values(seed, n, top)
        a = next_random(seed)
        b = next_random(seed)
        k = (a * 32768 + b) % (top + 1)
        ops = next_random(seed) % (n + 1)
        best = max_frequency(nums, k, ops)
        total += best
        check = (check * 31 + best) % 1000000007
    print(f"2000 random arrays: sum {total}, checksum {check}")


main()
