# LeetCode #3072 -- the ★ arm's mirror: the values ranked by a sorted
# copy without repeats, one Fenwick tree of counts per array, and
# greaterCount as the length minus the count up to the value's rank.
from bisect import bisect_left


def add(tree, rank):
    i = rank
    while i < len(tree):
        tree[i] += 1
        i += i & -i


def at_most(tree, rank):
    i = rank
    total = 0
    while i > 0:
        total += tree[i]
        i -= i & -i
    return total


def result_array(nums):
    ranks = sorted(set(nums))

    def rank_of(v):
        return bisect_left(ranks, v) + 1

    tree1 = [0] * (len(ranks) + 1)
    tree2 = [0] * (len(ranks) + 1)
    arr1 = [nums[0]]
    arr2 = [nums[1]]
    add(tree1, rank_of(nums[0]))
    add(tree2, rank_of(nums[1]))
    for v in nums[2:]:
        r = rank_of(v)
        greater1 = len(arr1) - at_most(tree1, r)
        greater2 = len(arr2) - at_most(tree2, r)
        if greater1 > greater2 or (greater1 == greater2 and len(arr1) <= len(arr2)):
            arr1.append(v)
            add(tree1, r)
        else:
            arr2.append(v)
            add(tree2, r)
    return arr1 + arr2


seed = 3072


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


def main():
    count, n = 8, 100000
    arrays = []
    for _ in range(count):
        nums = []
        for _ in range(n):
            hi = next_random()
            nums.append(1 + (hi * 32768 + next_random()) % 1000000000)
        arrays.append(nums)
    check = 0
    for nums in arrays:
        for i, v in enumerate(result_array(nums)):
            check = (check * 31 + v % 1000003 * (i + 1)) % 1000000007
    print(f"{count} arrays of {n} values: checksum {check}")


main()
