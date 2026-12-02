# LeetCode #2576: Find the Maximum Number of Marked Indices -- the ★ arm's
# two pointers over the sorted halves, benched; mirrors marked.kara.


def max_marked(nums):
    s = sorted(nums)
    n = len(s)
    j = n - n // 2
    pairs = 0
    for i in range(n // 2):
        while j < n and 2 * s[i] > s[j]:
            j += 1
        if j == n:
            break
        pairs += 1
        j += 1
    return 2 * pairs


seed = 2576


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


def draw():
    hi = next_random()
    return (hi * 32768 + next_random()) % 1000000000 + 1


def main():
    arrays = [[draw() for _ in range(2000)] for _ in range(100)]
    count = len(arrays)
    check = 0
    for p in range(100):
        for a in range(count):
            at = next_random() % 2000
            arrays[a][at] = draw()
        start = check % count
        for i in range(count):
            check = (check * 31 + max_marked(arrays[(start + i) % count]) + p) % 1000000007
    print(f"100 passes over 100 arrays of 2000 numbers: checksum {check}")


main()
