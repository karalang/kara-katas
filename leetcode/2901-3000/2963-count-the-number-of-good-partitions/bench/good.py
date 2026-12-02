# LeetCode #2963: Count the Number of Good Partitions -- Python mirror
# of good.kara (★): each number's last place, then one scan that closes
# a block where it reaches the furthest last place.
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
    count, rounds = 2000, 5
    cases = [[1 + i // 10 * 10 + next_random() % 12 for i in range(1000)] for _ in range(count)]
    check = 0
    for rnd in range(rounds):
        for nums in cases:
            check = (check * 31 + number_of_good_partitions(nums) + rnd) % 1000000007
    print(f"{count} arrays of 1000 numbers, {rounds} rounds: checksum {check}")


main()
