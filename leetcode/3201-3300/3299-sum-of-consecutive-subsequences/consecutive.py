# LeetCode #3299 -- Python mirror of consecutive.kara: for each
# direction, how many runs so far end at each value and the sum of their
# values; a new x extends every run ending at x - step and starts one of
# its own, and the single values, runs both ways, are taken off once.

MOD = 1000000007


def get_sum(nums):
    top = max(nums)
    total = 0
    for step in (1, -1):
        count = [0] * (top + 2)
        sums = [0] * (top + 2)
        for x in nums:
            runs = (count[x - step] + 1) % MOD
            value = (sums[x - step] + x * runs) % MOD
            count[x] = (count[x] + runs) % MOD
            sums[x] = (sums[x] + value) % MOD
            total = (total + value) % MOD
    for x in nums:
        total = (total - x % MOD + MOD) % MOD
    return total


seed = 0


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


def show(values):
    return "[" + ", ".join(str(v) for v in values) + "]"


def main():
    global seed
    examples = [[1, 2], [1, 4, 2, 3], [5], [3, 2, 1], [2, 2]]
    print(show([get_sum(nums) for nums in examples]))
    seed = 3299
    wide = []
    for _ in range(100000):
        high = next_random()
        low = next_random()
        wide.append(1 + (high * 32768 + low) % 100000)
    narrow = [1 + next_random() % 10 for _ in range(100000)]
    rising = list(range(1, 100001))
    print(show([get_sum(wide), get_sum(narrow), get_sum(rising)]))
    total = 0
    check = 0
    for _ in range(2000):
        n = 1 + next_random() % 8
        nums = [1 + next_random() % 5 for _ in range(n)]
        value = get_sum(nums)
        total += value
        check = (check * 31 + value) % 1000000007
    print(f"2000 random arrays: value sum {total}, checksum {check}")


main()
