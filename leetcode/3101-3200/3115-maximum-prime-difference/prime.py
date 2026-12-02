# LeetCode #3115 -- the ★ arm's mirror: a sieve up to 100, then the
# first prime from the left and the first from the right.


def maximum_prime_difference(nums):
    prime = [True] * 101
    prime[0] = prime[1] = False
    for p in range(2, 11):
        if prime[p]:
            for m in range(p * p, 101, p):
                prime[m] = False
    first = 0
    while not prime[nums[first]]:
        first += 1
    last = len(nums) - 1
    while not prime[nums[last]]:
        last -= 1
    return last - first


PRIMES = [2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 53, 59, 61, 67, 71, 73, 79, 83, 89, 97]
seed = 3115


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


def values(n):
    nums = [1 + next_random() % 100 for _ in range(n)]
    at = next_random() % n
    small = [2, 3, 5, 7][next_random() % 4]
    if not any(x in PRIMES for x in nums):
        nums[at] = small
    return nums


def main():
    print(f"{maximum_prime_difference([4, 2, 9, 5, 3])} {maximum_prime_difference([4, 8, 2, 8])}")
    wide = [[1, 4, 6, 8, 9, 10][next_random() % 6] if i < 100000 or i >= 200000 else 1 + next_random() % 100 for i in range(300000)]
    print(f"{maximum_prime_difference(wide)}")
    total = 0
    check = 0
    for _ in range(20000):
        n = 1 + next_random() % 30
        gap = maximum_prime_difference(values(n))
        total += gap
        check = (check * 31 + gap) % 1000000007
    print(f"20000 random arrays: distance sum {total}, checksum {check}")


main()
