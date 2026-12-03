# LeetCode #3299 -- the bench, in Python, the same as consecutive.kara:
# for each direction, how many runs so far end at each value and the sum
# of their values; a new x extends every run ending at x - step and
# starts one of its own, and the single values, runs both ways, are
# taken off once.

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



def main():
    # 30 arrays of 100000 values, the constraints' most, from 1 to 1000,
    # all drawn before any is answered
    global seed
    seed = 3299
    cases = [[1 + next_random() % 1000 for _ in range(100000)] for _ in range(30)]
    total = 0
    check = 0
    for nums in cases:
        value = get_sum(nums)
        total += value
        check = (check * 31 + value) % 1000000007
    print(f"30 arrays of 100000 values: value sum {total}, checksum {check}")


main()
