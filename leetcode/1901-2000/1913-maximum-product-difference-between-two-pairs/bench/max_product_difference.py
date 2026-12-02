# LeetCode #1913: Maximum Product Difference Between Two Pairs --
# the bench in Python: the ★ arm over 10000 calls, as max_product_difference.kara.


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
    seed = [1913]
    lists = [[1 + next_random(seed) % 10000 for _ in range(10000)] for _ in range(20)]
    check = 0
    for i in range(10000):
        best = max_product_difference(lists[(check + i) % 20])
        check = (check * 31 + best) % 1000000007
    print(f"10000 calls: checksum {check}")


main()
