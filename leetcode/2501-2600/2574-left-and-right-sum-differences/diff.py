# LeetCode #2574: Left and Right Sum Differences -- mirrors the ★ arm,
# diff.kara: one pass with the sum to the left kept as it goes.


def left_right_difference(nums):
    total = sum(nums)
    left = 0
    answer = []
    for x in nums:
        right = total - left - x
        answer.append(abs(left - right))
        left += x
    return answer


seed = 2574


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


def show(v):
    return "[" + ", ".join(str(x) for x in v) + "]"


def main():
    fixed = [[10, 4, 8, 3], [1], [1, 1], [5, 5, 5, 5, 5], [100000, 1, 100000], [1, 2, 3, 4, 5, 6]]
    for nums in fixed:
        print(f"{show(nums)} -> {show(left_right_difference(nums))}")
    for count, most, top in [(2000, 12, 100), (20, 1000, 100000)]:
        total = check = 0
        for _ in range(count):
            n = next_random() % most + 1
            nums = []
            for _ in range(n):
                hi = next_random()
                nums.append((hi * 32768 + next_random()) % top + 1)
            for d in left_right_difference(nums):
                total += d
                check = (check * 31 + d) % 1000000007
        print(f"{count} arrays of up to {most} numbers to {top}: total {total}, checksum {check}")


if __name__ == "__main__":
    main()
