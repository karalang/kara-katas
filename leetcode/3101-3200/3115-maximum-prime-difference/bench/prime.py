# LeetCode #3115 bench -- the ★ arm's mirror: a sieve up to 100, then the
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


seed = 3115


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


def main():
    count, n = 30, 500000
    # the first and last two fifths hold no prime, so each scan walks
    # two fifths of the array; the middle fifth is any value from 1 to 100
    cases = []
    for _ in range(count):
        nums = []
        for i in range(n):
            if i < 2 * n // 5 or i >= 3 * n // 5:
                nums.append([1, 4, 6, 8, 9, 10][next_random() % 6])
            else:
                nums.append(1 + next_random() % 100)
        cases.append(nums)
    check = 0
    for nums in cases:
        check = (check * 31 + maximum_prime_difference(nums)) % 1000000007
    print(f"{count} arrays of {n} values: checksum {check}")


main()
