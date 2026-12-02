# LeetCode #2587: Rearrange Array to Maximize Prefix Score -- Python
# mirror of the ★ arm (prefix.kara): the numbers sorted from largest,
# added up, and counted until the sum stops being positive.


def max_score(nums):
    total = 0
    score = 0
    for x in sorted(nums, reverse=True):
        total += x
        if total <= 0:
            break
        score += 1
    return score


# ---- test harness ---------------------------------------------------------

seed = 2587


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


def show(nums):
    return "[" + ", ".join(str(v) for v in nums) + "]"


def main():
    fixed = [
        [2, -1, 0, 1, -3, 3, -3],
        [-2, -3, 0],
        [1],
        [0],
        [-1, 1],
        [0, 0, 5, 0, -5],
    ]
    for nums in fixed:
        print(f"{show(nums)} -> {max_score(nums)}")
    big = [1000000] * 2200 + [-1000000] * 2200
    print(f"2200 of 10^6 and 2200 of -10^6 -> {max_score(big)}")
    for count, most, top in [(2000, 12, 10), (20, 300, 1000000)]:
        total = check = 0
        for _ in range(count):
            n = next_random() % most + 1
            nums = []
            for _ in range(n):
                high = next_random()
                nums.append((high * 32768 + next_random()) % (2 * top + 1) - top)
            score = max_score(nums)
            total += score
            check = (check * 31 + score) % 1000000007
        print(f"{count} arrays of up to {most} values to {top}: total {total}, checksum {check}")


if __name__ == "__main__":
    main()
