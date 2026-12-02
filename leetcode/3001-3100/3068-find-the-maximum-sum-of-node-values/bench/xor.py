# LeetCode #3068 -- the bench twin of xor.kara.


def maximum_value_sum(nums, k, edges):
    total = 0
    taken = 0
    least = 2 ** 63 - 1
    for v in nums:
        gain = (v ^ k) - v
        total += v
        if gain > 0:
            total += gain
            taken += 1
        least = min(least, abs(gain))
    return total if taken % 2 == 0 else total - least


seed = 3068


def nr():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


def main():
    count, size, rounds = 100, 20000, 10
    cases = []
    trees = []
    for _ in range(count):
        nums = []
        for _ in range(size):
            hi = nr()
            nums.append((hi * 32768 + nr()) % 1000000001)
        cases.append(nums)
        trees.append([[nr() % v, v] for v in range(1, size)])
    check = 0
    for rnd in range(rounds):
        for c in range(count):
            best = maximum_value_sum(cases[c], 1 + (rnd * 99991 + c * 7919) % 1000000000, trees[c])
            check = (check * 31 + best % 1000000007) % 1000000007
    print(f"{count} trees of {size} nodes, {rounds} rounds: checksum {check}")


main()
