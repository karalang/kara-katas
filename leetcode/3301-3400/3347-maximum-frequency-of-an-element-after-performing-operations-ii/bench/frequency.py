# LeetCode #3347 -- the bench, in Python, the same as frequency.kara:
# sorted, and for each distinct value v the targets v - k, v and v + k
# tried, bisect counting the values in [x - k, x + k] and those equal to
# x.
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


def main():
    # 20 arrays of 100000 values, the constraints' most, all drawn before
    # any is answered: values up to a top of 10^3 to 10^9, k up to 10^6,
    # and up to 100000 operations
    seed = [3347]
    cases = []
    for _ in range(20):
        top = 10 ** (3 + next_random(seed) % 7)
        nums = []
        for _ in range(100000):
            a = next_random(seed)
            b = next_random(seed)
            nums.append(1 + (a * 32768 + b) % top)
        k = next_random(seed) * 32 % 1000001
        ops = next_random(seed) * 4 % 100001
        cases.append((nums, k, ops))
    total = 0
    check = 0
    for nums, k, ops in cases:
        best = max_frequency(nums, k, ops)
        total += best
        check = (check * 31 + best) % 1000000007
    print(f"{len(cases)} arrays of 100000 values: sum {total}, checksum {check}")


main()
