# LeetCode #1913: Maximum Product Difference Between Two Pairs --
# the ★ arm in Python


def max_product_difference(nums):
    big1, big2 = 0, 0
    small1, small2 = 2**63 - 1, 2**63 - 1
    for x in nums:
        if x > big1:
            big2 = big1
            big1 = x
        elif x > big2:
            big2 = x
        if x < small1:
            small2 = small1
            small1 = x
        elif x < small2:
            small2 = x
    return big1 * big2 - small1 * small2


def next_random(seed):
    seed[0] = (seed[0] * 1103515245 + 12345) % 2147483648
    return seed[0] // 65536


def main():
    print(f"{max_product_difference([5, 6, 2, 7, 4])} {max_product_difference([4, 2, 5, 9, 7, 4, 8])}")
    edges = [[7, 7, 7, 7], [1, 10000, 1, 10000], [1, 2, 3, 4], [4, 3, 2, 1], [9, 1, 9, 5, 3], [2, 2, 8, 2, 6]]
    print(" ".join(str(max_product_difference(e)) for e in edges))
    seed = [1913]
    wild = [1 + next_random(seed) % 10000 for _ in range(10000)]
    same = [10000] * 10000
    rising = list(range(1, 10001))
    falling = list(range(10000, 0, -1))
    print(f"the most: {max_product_difference(wild)} {max_product_difference(same)} {max_product_difference(rising)} {max_product_difference(falling)}")
    twice = 0
    check = 0
    for _ in range(3000):
        n = 4 + next_random(seed) % 9
        nums = [1 + next_random(seed) % 9 for _ in range(n)]
        d = max_product_difference(nums)
        if nums.count(max(nums)) >= 2:
            twice += 1
        check = (check * 31 + d) % 1000000007
    print(f"3000 random cases: {twice} whose largest number comes twice or more, checksum {check}")


main()
