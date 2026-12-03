# LeetCode #3265 -- sorted ascending, each number lists every value one
# swap of its digits makes, itself included, and counts the earlier
# numbers that hold one of them. The bench, in Python.


def swaps(x):
    digits = list(str(x))
    values = {x}
    for i in range(len(digits)):
        for j in range(i + 1, len(digits)):
            swapped = list(digits)
            swapped[i], swapped[j] = swapped[j], swapped[i]
            values.add(int("".join(swapped)))
    return values


def count_pairs(nums):
    seen = {}
    pairs = 0
    for x in sorted(nums):
        for v in swaps(x):
            pairs += seen.get(v, 0)
        seen[x] = seen.get(x, 0) + 1
    return pairs


seed = 3265


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


def shuffled(value, swaps_wanted):
    # value with up to swaps_wanted random pairs of its digits exchanged,
    # its leading zeros then dropped; never 0
    digits = [int(c) for c in str(value)]
    for _ in range(swaps_wanted):
        a = next_random() % len(digits)
        b = next_random() % len(digits)
        digits[a], digits[b] = digits[b], digits[a]
    result = 0
    for d in digits:
        result = result * 10 + d
    return value if result == 0 else result


def main():
    # 4500 arrays of 100 numbers, the constraints' most, each number 0
    # to 2 random swaps of one of four 7-digit bases, all drawn before any
    # is answered
    bases = [1000000, 1020304, 1234567, 9876500]
    cases = []
    for _ in range(4500):
        nums = []
        for _ in range(100):
            b = bases[next_random() % 4]
            w = next_random() % 3
            nums.append(shuffled(b, w))
        cases.append(nums)
    total = check = 0
    for nums in cases:
        pairs = count_pairs(nums)
        total += pairs
        check = (check * 31 + pairs) % 1000000007
    print(f"4500 arrays of 100 numbers: pair sum {total}, checksum {check}")


main()
