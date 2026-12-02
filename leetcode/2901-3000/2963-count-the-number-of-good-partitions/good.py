# LeetCode #2963: Count the Number of Good Partitions -- Python mirror
# of good.kara (★): each number's last place, then one scan that closes
# a block where it reaches the furthest last place; k blocks give
# 2^(k - 1) partitions.
P = 1000000007


def number_of_good_partitions(nums):
    last = {}
    for i, x in enumerate(nums):
        last[x] = i
    reach = 0
    ways = 1
    for i, x in enumerate(nums):
        reach = max(reach, last[x])
        if i == reach and i + 1 < len(nums):
            ways = ways * 2 % P
    return ways


seed = 2963


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


def main():
    print(f"{number_of_good_partitions([1, 2, 3, 4])} {number_of_good_partitions([1, 1, 1, 1])} {number_of_good_partitions([1, 2, 1, 3])}")
    rising = list(range(1, 100001))
    pairs = [1 + (i // 2 * 7919) % 1000000000 for i in range(100000)]
    flat = [7] * 100000
    print(f"{number_of_good_partitions(rising)} {number_of_good_partitions(pairs)} {number_of_good_partitions(flat)}")
    total = 0
    check = 0
    for _ in range(20000):
        n = 1 + next_random() % 60
        top = [3, 10, 1000000000][next_random() % 3]
        nums = [1 + (next_random() * 32768 + next_random()) % top for _ in range(n)]
        found = number_of_good_partitions(nums)
        total += found
        check = (check * 31 + found) % 1000000007
    print(f"20000 random cases: {total} partitions, checksum {check}")


main()
