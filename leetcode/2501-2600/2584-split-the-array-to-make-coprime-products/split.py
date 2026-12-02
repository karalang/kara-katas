# LeetCode #2584: Split the Array to Make Coprime Products -- Python
# mirror of the ★ arm (split.kara): each number factored by trial
# division, the last place of each prime kept, and a sweep carrying the
# furthest last place of any prime seen so far.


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


# ---- test harness ---------------------------------------------------------

seed = 2584


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


def primes_below(limit):
    return [p for p in range(2, limit) if all(p % d != 0 for d in range(2, p) if d * d <= p)]


def show(nums):
    return "[" + ", ".join(str(v) for v in nums) + "]"


def main():
    fixed = [
        [4, 7, 8, 15, 3, 5],
        [4, 7, 15, 8, 3, 5],
        [1, 1],
        [2, 2],
        [2, 3],
        [6, 35, 77, 11],
        [999983, 1000000, 999983],
    ]
    for nums in fixed:
        print(f"{show(nums)} -> {find_valid_split(nums)}")
    total = check = 0
    for _ in range(2000):
        n = next_random() % 11 + 2
        nums = [next_random() % 30 + 1 for _ in range(n)]
        at = find_valid_split(nums)
        total += at
        check = (check * 31 + at + 1) % 1000000007
    print(f"2000 arrays of up to 12 values to 30: total {total}, checksum {check}")
    primes = primes_below(1000)
    total = check = 0
    for _ in range(20):
        n = next_random() % 299 + 2
        nums = []
        for j in range(n):
            a = primes[j // 3 + next_random() % 3]
            b = primes[j // 3 + next_random() % 3]
            nums.append(a * b)
        at = find_valid_split(nums)
        total += at
        check = (check * 31 + at + 1) % 1000000007
    print(f"20 arrays of up to 300 products of nearby primes: total {total}, checksum {check}")


if __name__ == "__main__":
    main()
