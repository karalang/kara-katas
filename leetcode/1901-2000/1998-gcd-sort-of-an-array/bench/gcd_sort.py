# LeetCode #1998: GCD Sort of an Array -- bench, the ★ arm in Python


def find(parent, x):
    while parent[x] != x:
        parent[x] = parent[parent[x]]
        x = parent[x]
    return x


def gcd_sort(nums):
    most = max(nums)
    smallest = list(range(most + 1))
    p = 2
    while p * p <= most:
        if smallest[p] == p:
            m = p * p
            while m <= most:
                if smallest[m] == m:
                    smallest[m] = p
                m += p
        p += 1
    parent = list(range(most + 1))
    for v in nums:
        x = v
        while x > 1:
            q = smallest[x]
            a, b = find(parent, v), find(parent, q)
            parent[a] = b
            while x % q == 0:
                x //= q
    srt = sorted(nums)
    for i in range(len(nums)):
        if find(parent, nums[i]) != find(parent, srt[i]):
            return False
    return True


seed = 1998


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


def main():
    lists = []
    for k in range(10):
        nums = []
        for _ in range(30000):
            v = 2 + next_random() % 99999
            nums.append(v - v % 2 if k % 2 == 0 else v)
        lists.append(nums)
    check = 0
    for _ in range(100):
        check = (check * 3 + (2 if gcd_sort(lists[check % 10]) else 1)) % 1000000007
    print(f"100 calls: checksum {check}")


main()
