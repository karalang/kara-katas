# LeetCode #1955 bench: ten lists of 10^5 values built once, five of
# random 0s, 1s and 2s and five of runs of 1 to 20 of each in turn, then 500
# calls of the ★ arm, each on the list the checksum so far picks.

MOD = 1000000007


def count_special_subsequences(nums):
    # `zeros` counts the subsequences of zeros alone, `ones` those of zeros
    # then ones, `twos` the special ones
    zeros = ones = twos = 0
    for x in nums:
        if x == 0:
            zeros = (2 * zeros + 1) % MOD
        elif x == 1:
            ones = (2 * ones + zeros) % MOD
        else:
            twos = (2 * twos + ones) % MOD
    return twos


seed = 1955


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


lists = []
for k in range(10):
    nums = []
    stage = 0
    while len(nums) < 100000:
        if k % 2 == 0:
            nums.append(next_random() % 3)
        else:
            run = 1 + next_random() % 20
            for _ in range(run):
                if len(nums) < 100000:
                    nums.append(stage)
            stage = (stage + 1) % 3
    lists.append(nums)
check = 0
for _ in range(500):
    check = (check * 31 + count_special_subsequences(lists[check % 10])) % 1000000007
print(f"500 calls: checksum {check}")
