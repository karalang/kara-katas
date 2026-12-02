# LeetCode #2576: Find the Maximum Number of Marked Indices -- the ★ arm's
# two pointers over the sorted halves, mirrored; prints what marked.kara
# prints.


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


def show(v):
    return "[" + ", ".join(str(x) for x in v) + "]"


def main():
    fixed = [[3, 5, 2, 4], [9, 2, 5, 4], [7, 6, 8], [1], [1, 2], [1, 1, 2, 2, 3, 4],
             [1000000000, 500000000, 999999999]]
    for nums in fixed:
        print(f"{show(nums)} -> {max_marked(nums)}")
    for count, most, top in [(2000, 12, 20), (20, 1000, 1000000000)]:
        total = check = 0
        for _ in range(count):
            n = next_random() % most + 1
            nums = []
            for _ in range(n):
                hi = next_random()
                nums.append((hi * 32768 + next_random()) % top + 1)
            marked = max_marked(nums)
            total += marked
            check = (check * 31 + marked) % 1000000007
        print(f"{count} arrays of up to {most} numbers to {top}: total {total}, checksum {check}")


if __name__ == "__main__":
    main()
