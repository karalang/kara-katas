# LeetCode #2592: Maximize Greatness of an Array -- Python mirror of the
# ★ arm (greatness.kara): sort, then two pointers over the sorted numbers.


def maximize_greatness(nums):
    s = sorted(nums)
    j = 0
    for x in s:
        if x > s[j]:
            j += 1
    return j


# ---- test harness ---------------------------------------------------------

seed = 2592


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


def show(nums):
    return "[" + ", ".join(str(x) for x in nums) + "]"


def main():
    fixed = [
        [1, 3, 5, 2, 1, 3, 1],
        [1, 2, 3, 4],
        [5],
        [2, 2, 2],
        [1, 1, 2, 2],
        [1000000000, 0],
    ]
    for nums in fixed:
        print(f"{show(nums)} -> {maximize_greatness(nums)}")
    print(f"2000 numbers i % 50 -> {maximize_greatness([i % 50 for i in range(2000)])}")
    for count, most, top in [(2000, 12, 6), (20, 300, 50)]:
        total = 0
        check = 0
        for _ in range(count):
            n = next_random() % most + 1
            nums = [next_random() % top for _ in range(n)]
            answer = maximize_greatness(nums)
            total += answer
            check = (check * 31 + answer) % 1000000007
        print(f"{count} arrays of up to {most} values below {top}: total {total}, checksum {check}")


main()
