# LeetCode #1866: Number of Ways to Rearrange Sticks With K Sticks Visible --
# the ★ arm in Python

MOD = 1000000007


def rearrange_sticks(n, k):
    # ways[j]: the arrangements of the sticks so far with `j` visible. Each
    # new stick is the shortest yet and goes in at the left end, where it is
    # seen, or behind any of the `i - 1` taller ones, where it is not
    ways = [0] * (k + 1)
    ways[0] = 1
    for i in range(1, n + 1):
        for j in range(k, 0, -1):
            ways[j] = (ways[j - 1] + (i - 1) * ways[j]) % MOD
        ways[0] = 0
    return ways[k]


# ---- test harness ---------------------------------------------------------

seed = 0


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


def main():
    global seed
    print(f"{rearrange_sticks(3, 2)} {rearrange_sticks(5, 5)} {rearrange_sticks(20, 11)}")
    print(f"{rearrange_sticks(1, 1)} {rearrange_sticks(2, 1)} {rearrange_sticks(4, 1)} {rearrange_sticks(6, 2)}")
    print(f"the most: {rearrange_sticks(1000, 1000)} {rearrange_sticks(1000, 1)} {rearrange_sticks(1000, 500)}")
    seed = 1866
    check = 0
    for _ in range(3000):
        n = 1 + next_random() % 12
        k = 1 + next_random() % n
        check = (check * 31 + rearrange_sticks(n, k)) % 1000000007
    print(f"3000 random cases: checksum {check}")


main()
