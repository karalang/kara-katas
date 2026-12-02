# LeetCode #2593: Find Score of an Array After Marking All Elements --
# Python mirror of the ★ arm (score.kara): the indices sorted by (value,
# index), each unmarked one adding its value and marking its neighbours.


def find_score(nums):
    n = len(nums)
    order = sorted(range(n), key=lambda i: (nums[i], i))
    marked = [False] * (n + 2)
    score = 0
    for i in order:
        if not marked[i + 1]:
            score += nums[i]
            marked[i] = marked[i + 1] = marked[i + 2] = True
    return score


# ---- test harness ---------------------------------------------------------

seed = 2593


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


def show(nums):
    return "[" + ", ".join(str(x) for x in nums) + "]"


def main():
    fixed = [
        [2, 1, 3, 4, 5, 2],
        [2, 3, 5, 1, 3, 2],
        [5],
        [1, 1, 1, 1],
        [3, 2, 1],
        [1, 2, 3, 4, 5],
    ]
    for nums in fixed:
        print(f"{show(nums)} -> {find_score(nums)}")
    spread = [(37 * i) % 1000 * 1000 + 1000 for i in range(3000)]
    print(f"3000 spread numbers -> {find_score(spread)}")
    for count, most, top in [(2000, 12, 5), (20, 300, 1000000)]:
        total = 0
        check = 0
        for _ in range(count):
            n = next_random() % most + 1
            nums = [(next_random() * 32768 + next_random()) % top + 1 for _ in range(n)]
            answer = find_score(nums)
            total += answer
            check = (check * 31 + answer) % 1000000007
        print(f"{count} arrays of up to {most} values to {top}: total {total}, checksum {check}")


main()
