# LeetCode #3267 -- the bench, in Python, the same as pairs.kara: sorted ascending, each
# number lists every value up to two swaps of its own digits make,
# itself included, and counts how many earlier numbers hold one of them.


def value_of(digits):
    v = 0
    for d in digits:
        v = v * 10 + d
    return v


def reachable(x):
    digits = []
    rest = x
    while rest > 0:
        digits.append(rest % 10)
        rest //= 10
    digits.reverse()
    d = len(digits)
    values = {x}
    for i in range(d):
        for j in range(i + 1, d):
            digits[i], digits[j] = digits[j], digits[i]
            values.add(value_of(digits))
            for p in range(d):
                for q in range(p + 1, d):
                    digits[p], digits[q] = digits[q], digits[p]
                    values.add(value_of(digits))
                    digits[p], digits[q] = digits[q], digits[p]
            digits[i], digits[j] = digits[j], digits[i]
    return values


def count_pairs(nums):
    seen = {}
    pairs = 0
    for x in sorted(nums):
        for v in reachable(x):
            pairs += seen.get(v, 0)
        seen[x] = seen.get(x, 0) + 1
    return pairs


def next_random(seed):
    seed[0] = (seed[0] * 1103515245 + 12345) % 2147483648
    return seed[0] // 65536


def shuffled(value, swaps, seed):
    digits = [int(c) for c in str(value)]
    for _ in range(swaps):
        a = next_random(seed) % len(digits)
        b = next_random(seed) % len(digits)
        digits[a], digits[b] = digits[b], digits[a]
    result = 0
    for d in digits:
        result = result * 10 + d
    return value if result == 0 else result


def main():
    # 10 arrays of 2000 numbers below 10^7, each up to four swaps of one of
    # a handful of 7-digit bases, all drawn before any is answered
    seed = [3267]
    bases = [1234567, 1100220, 1002003, 9876543, 5050505]
    cases = []
    for _ in range(10):
        nums = []
        for _ in range(2000):
            base = bases[next_random(seed) % 5]
            s = next_random(seed) % 5
            nums.append(shuffled(base, s, seed))
        cases.append(nums)
    total = 0
    check = 0
    for nums in cases:
        pairs = count_pairs(nums)
        total += pairs
        check = (check * 31 + pairs) % 1000000007
    print(f"10 arrays of 2000 numbers: pair sum {total}, checksum {check}")


main()
