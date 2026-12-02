# LeetCode #1998: GCD Sort of an Array -- the ★ arm in Python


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


# ---- test harness ----------------------------------------------------------

seed = 1998


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


def tf(ok):
    return "t" if ok else "f"


def main():
    print(f"{tf(gcd_sort([7, 21, 3]))} {tf(gcd_sort([5, 2, 6, 2]))} {tf(gcd_sort([10, 5, 9, 3, 15]))}")
    edges = [
        gcd_sort([97]),
        gcd_sort([2, 3, 5, 7]),
        gcd_sort([3, 2]),
        gcd_sort([6, 4]),
        gcd_sort([5, 7, 5, 3]),
        gcd_sort([5, 15, 3]),
        gcd_sort([15, 7, 10, 21, 6]),
    ]
    print(" ".join(tf(ok) for ok in edges))
    evens = [100000 - 2 * i for i in range(30000)]
    primes = []
    v = 100000
    while len(primes) < 30000 // 4:
        prime = True
        d = 2
        while d * d <= v:
            if v % d == 0:
                prime = False
                break
            d += 1
        if prime:
            primes.append(v)
        v -= 1
    rnd = [2 + next_random() % 99999 for _ in range(30000)]
    print(f"the most: {tf(gcd_sort(evens))} {tf(gcd_sort(primes))} {tf(gcd_sort(rnd))}")
    sortable = 0
    check = 0
    for _ in range(3000):
        n = 1 + next_random() % 10
        nums = [2 + next_random() % 29 for _ in range(n)]
        ok = gcd_sort(nums)
        if ok:
            sortable += 1
        check = (check * 3 + (2 if ok else 1)) % 1000000007
    print(f"3000 random cases: {sortable} sortable, checksum {check}")


main()
