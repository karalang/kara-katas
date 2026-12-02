# LeetCode #3046 -- the bench twin of split.py.


def is_possible_to_split(nums):
    counts = {}
    for x in nums:
        counts[x] = counts.get(x, 0) + 1
    return all(c <= 2 for c in counts.values())


seed = 3046


def nr():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


def main():
    count, size, rounds = 20000, 100, 10
    cases = [[1 + nr() % 100 for _ in range(size)] for _ in range(count)]
    check = 0
    for rnd in range(rounds):
        for nums in cases:
            split = 2 if is_possible_to_split(nums) else 1
            check = (check * 31 + split + rnd) % 1000000007
    print(f"{count} arrays of {size} numbers, {rounds} rounds: checksum {check}")


main()
