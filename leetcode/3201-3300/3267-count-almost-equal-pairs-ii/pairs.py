# LeetCode #3267 -- Python mirror of pairs.kara: sorted ascending, each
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


# ---- the harness: the same in every arm --------------------------------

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


def show(v):
    return "[" + ", ".join(str(x) for x in v) + "]"


def main():
    cases = [
        [1023, 2310, 2130, 213],
        [1, 10, 100],
        [1234, 4321],
        [1234, 2341],
        [123, 312],
        [10, 1000, 100000, 1],
        [5, 5, 5],
    ]
    print(show([count_pairs(nums) for nums in cases]))
    seed = [3267]
    near = []
    for _ in range(500):
        s = 1 + next_random(seed) % 3
        near.append(shuffled(1234567, s, seed))
    round_ = []
    for _ in range(500):
        s = 1 + next_random(seed) % 3
        round_.append(shuffled(1100220, s, seed))
    zeros = []
    for _ in range(500):
        s = 1 + next_random(seed) % 3
        zeros.append(shuffled(1002003, s, seed))
    random = []
    for _ in range(500):
        a = next_random(seed)
        b = next_random(seed)
        random.append(1 + (a * 32768 + b) % 9999999)
    print(f"{count_pairs(near)} {count_pairs(round_)} {count_pairs(zeros)} {count_pairs(random)}")
    bases = [12, 105, 3003, 4321, 90210, 120000, 654321, 1020304]
    total = 0
    check = 0
    for _ in range(2000):
        n = 2 + next_random(seed) % 19
        nums = []
        for _ in range(n):
            base = bases[next_random(seed) % 8]
            s = next_random(seed) % 5
            nums.append(shuffled(base, s, seed))
        pairs = count_pairs(nums)
        total += pairs
        check = (check * 31 + pairs) % 1000000007
    print(f"2000 random arrays: pair sum {total}, checksum {check}")


main()
