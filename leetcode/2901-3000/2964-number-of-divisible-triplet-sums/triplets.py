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
    print(f"{divisible_triplet_count([3, 3, 4, 7, 8], 5)} {divisible_triplet_count([3, 3, 3, 3], 3)} {divisible_triplet_count([3, 3, 3, 3], 6)}")
    big = [1 + (next_random() * 32768 + next_random()) % 1000000000 for _ in range(1000)]
    print(f"{divisible_triplet_count(big, 7)} {divisible_triplet_count(big, 1)}")
    total = 0
    check = 0
    for _ in range(5000):
        n = 3 + next_random() % 58
        top = [10, 1000000000][next_random() % 2]
        nums = [1 + (next_random() * 32768 + next_random()) % top for _ in range(n)]
        d = 1 + (next_random() * 32768 + next_random()) % [5, 50, 1000000000][next_random() % 3]
        found = divisible_triplet_count(nums, d)
        total += found
        check = (check * 31 + found) % 1000000007
    print(f"5000 random cases: {total} triplets, checksum {check}")


main()
