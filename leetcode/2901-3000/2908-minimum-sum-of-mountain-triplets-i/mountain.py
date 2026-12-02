# LeetCode #2908: Minimum Sum of Mountain Triplets I -- the Python mirror
# of the ★ arm (mountain.kara): every triplet tried.


def minimum_sum(nums):
    n = len(nums)
    best = -1
    for i in range(n):
        for j in range(i + 1, n):
            for k in range(j + 1, n):
                if nums[i] < nums[j] and nums[k] < nums[j]:
                    s = nums[i] + nums[j] + nums[k]
                    if best < 0 or s < best:
                        best = s
    return best


seed = 2908


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


def main():
    print(f"{minimum_sum([8, 6, 1, 5, 3])} {minimum_sum([5, 4, 8, 7, 10, 2])} {minimum_sum([6, 5, 4, 3, 4, 5])}")
    none = total = check = 0
    for _ in range(20000):
        n = 3 + next_random() % 48
        top = 1 + next_random() % 50
        nums = [1 + next_random() % top for _ in range(n)]
        best = minimum_sum(nums)
        if best < 0:
            none += 1
        else:
            total += best
        check = (check * 31 + best + 1) % 1000000007
    print(f"20000 random cases: {none} with no mountain, sums total {total}, checksum {check}")


main()
