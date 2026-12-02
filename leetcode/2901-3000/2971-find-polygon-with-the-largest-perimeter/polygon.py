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
    print(f"{largest_perimeter([5, 5, 5])} {largest_perimeter([1, 12, 1, 2, 5, 50, 3])} {largest_perimeter([5, 5, 50])}")
    big = [1 + (next_random() * 32768 + next_random()) % 1000000000 for _ in range(100000)]
    powers = [1 << p for p in range(30)]
    print(f"{largest_perimeter(big)} {largest_perimeter(powers)}")
    total = 0
    check = 0
    for _ in range(20000):
        n = 3 + next_random() % 58
        if next_random() % 3 == 2:
            v = [1 + next_random() % 3]
            s = v[0]
            while len(v) < min(n, 30):
                x = max(s + next_random() % 5 - 2, 1)
                v.append(x)
                s += x
            v.reverse()
            nums = v
        else:
            top = [10, 1000, 1000000000][next_random() % 3]
            nums = [1 + (next_random() * 32768 + next_random()) % top for _ in range(n)]
        found = largest_perimeter(nums)
        total += found
        check = (check * 31 + found + 1) % 1000000007
    print(f"20000 random cases: {total} in all, checksum {check}")


main()
