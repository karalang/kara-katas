# LeetCode #3265 -- Python mirror of the starred arm: sorted ascending,
# each number lists every value one swap of its digits makes, itself
# included, and counts the earlier numbers that hold one of them.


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
    cases = [
        [3, 12, 30, 17, 21],
        [1, 1, 1, 1, 1],
        [123, 231],
        [100, 1, 10, 1000],
        [1234, 2143, 4321],
        [5, 50, 500, 5, 50],
    ]
    print("[" + ", ".join(str(count_pairs(nums)) for nums in cases) + "]")
    near = []
    for _ in range(100):
        w = 1 + next_random() % 2
        near.append(shuffled(1234567, w))
    round_ = []
    for _ in range(100):
        w = 1 + next_random() % 2
        round_.append(shuffled(1000000, w))
    random = []
    for _ in range(100):
        x = next_random()
        y = next_random()
        random.append(1 + (x * 32768 + y) % 1000000)
    print(f"{count_pairs(near)} {count_pairs(round_)} {count_pairs(random)}")
    bases = [12, 105, 3003, 4321, 90210, 120000, 654321]
    total = check = 0
    for _ in range(3000):
        n = 2 + next_random() % 29
        nums = []
        for _ in range(n):
            b = bases[next_random() % 7]
            w = next_random() % 3
            nums.append(shuffled(b, w))
        pairs = count_pairs(nums)
        total += pairs
        check = (check * 31 + pairs) % 1000000007
    print(f"3000 random arrays: pair sum {total}, checksum {check}")


main()
