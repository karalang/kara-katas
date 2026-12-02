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


def nr():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


def wide():
    hi = nr()
    return hi * 32768 + nr()


def fold(result):
    check = 0
    for i, v in enumerate(result):
        check = (check * 31 + v % 1000003 * (i + 1)) % 1000000007
    return check


def show(v):
    return "[" + ", ".join(str(x) for x in v) + "]"


def main():
    print(f"{show(result_array([2, 1, 3, 3]))} {show(result_array([5, 14, 3, 1, 2]))} {show(result_array([3, 3, 3, 3]))}")
    rising = list(range(1, 5001))
    falling = rising[::-1]
    drawn = [1 + wide() % 1000000000 for _ in range(5000)]
    print(f"{fold(result_array(rising))} {fold(result_array(falling))} {fold(result_array(drawn))}")
    check = 0
    for _ in range(2000):
        n = 3 + nr() % 58
        top = [3, 50, 1000000000][nr() % 3]
        nums = [1 + wide() % top for _ in range(n)]
        check = (check * 31 + fold(result_array(nums))) % 1000000007
    print(f"2000 random arrays: checksum {check}")


main()
