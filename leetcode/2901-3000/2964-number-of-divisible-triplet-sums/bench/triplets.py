# LeetCode #2964: Number of Divisible Triplet Sums -- Python mirror of
# triplets.kara (★): the middle index fixed in turn, the remainders
# before it counted, and each k after it looking up the remainder an i
# needs.


def divisible_triplet_count(nums, d):
    n = len(nums)
    before = {}
    count = 0
    for j in range(n):
        for k in range(j + 1, n):
            need = (d - (nums[j] + nums[k]) % d) % d
            count += before.get(need, 0)
        r = nums[j] % d
        before[r] = before.get(r, 0) + 1
    return count


seed = 2964


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


def main():
    count, rounds = 20, 3
    cases = []
    for _ in range(count):
        nums = [1 + (next_random() * 32768 + next_random()) % 1000000000 for _ in range(1000)]
        d = 1 + next_random() % 100
        cases.append((nums, d))
    check = 0
    for rnd in range(rounds):
        for nums, d in cases:
            check = (check * 31 + divisible_triplet_count(nums, d) + rnd) % 1000000007
    print(f"{count} arrays of 1000 numbers, {rounds} rounds: checksum {check}")


main()
