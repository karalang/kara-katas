# LeetCode #1866: Number of Ways to Rearrange Sticks With K Sticks Visible
# -- the bench in Python: the same ★ algorithm and workload as
# rearrange_sticks.kara.

MOD = 1000000007


def rearrange_sticks(n, k):
    ways = [0] * (k + 1)
    ways[0] = 1
    for i in range(1, n + 1):
        for j in range(k, 0, -1):
            ways[j] = (ways[j - 1] + (i - 1) * ways[j]) % MOD
        ways[0] = 0
    return ways[k]


def main():
    check = 0
    for call in range(600):
        r = check * 7 + call
        n = 500 + r % 501
        k = 1 + r % n
        check = (check * 31 + rearrange_sticks(n, k)) % 1000000007
    print(f"600 calls: checksum {check}")


main()
