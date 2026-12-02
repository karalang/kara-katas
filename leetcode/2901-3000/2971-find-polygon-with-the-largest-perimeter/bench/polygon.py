# LeetCode #2971: Find Polygon With the Largest Perimeter -- Python
# mirror of polygon.kara (★): sorted rising, the numbers before each one
# summed; the last side they add up to more than gives the largest
# perimeter.


def largest_perimeter(nums):
    before = 0
    best = -1
    for x in sorted(nums):
        if before > x:
            best = before + x
        before += x
    return best


seed = 2971


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


def main():
    count, rounds = 2000, 5
    cases = [[1 + (next_random() * 32768 + next_random()) % 1000000000 for _ in range(1000)] for _ in range(count)]
    check = 0
    for rnd in range(rounds):
        for nums in cases:
            check = (check * 31 + largest_perimeter(nums) % 1000000007 + rnd) % 1000000007
    print(f"{count} lists of 1000 numbers, {rounds} rounds: checksum {check}")


main()
