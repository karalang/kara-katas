# LeetCode #2584: Split the Array to Make Coprime Products -- the ★ arm in
# Python, benched: the same trial division and sweep and the same
# workload as split.kara.


def find_valid_split(nums):
    n = len(nums)
    factors = []
    last = {}
    for i in range(n):
        x = nums[i]
        primes = []
        p = 2
        while p * p <= x:
            if x % p == 0:
                primes.append(p)
                while x % p == 0:
                    x //= p
            p += 1
        if x > 1:
            primes.append(x)
        for q in primes:
            last[q] = i
        factors.append(primes)
    reach = 0
    for i in range(n - 1):
        for q in factors[i]:
            reach = max(reach, last[q])
        if reach == i:
            return i
    return -1


seed = 2584


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


def wide():
    hi = next_random()
    return hi * 32768 + next_random()


def main():
    arrays = [[wide() % 1000000 + 1 for _ in range(10000)] for _ in range(4)]
    count = len(arrays)
    check = 0
    for p in range(20):
        for a in range(count):
            at = wide() % 10000
            arrays[a][at] = wide() % 1000000 + 1
        start = check % count
        for i in range(count):
            check = (check * 31 + find_valid_split(arrays[(start + i) % count]) + 1 + p) % 1000000007
    print(f"20 passes over 4 arrays of 10000 values to 10^6: checksum {check}")


main()
