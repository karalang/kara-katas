# LeetCode #2967: Minimum Cost to Make Array Equalindromic -- Python
# mirror of equal.kara (★): the nearest palindromes at or below and at
# or above the median, found by stepping and reversing the digits.


def reversed_digits(x):
    rest, back = x, 0
    while rest > 0:
        back = back * 10 + rest % 10
        rest //= 10
    return back


def cost(nums, y):
    return sum(abs(x - y) for x in nums)


def minimum_cost(nums):
    s = sorted(nums)
    median = s[len(s) // 2]
    low = median
    while reversed_digits(low) != low:
        low -= 1
    high = median
    while reversed_digits(high) != high:
        high += 1
    return min(cost(s, low), cost(s, high))


seed = 2967


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


def main():
    count, rounds = 1000, 3
    cases = [[1 + (next_random() * 32768 + next_random()) % 1000000000 for _ in range(1000)] for _ in range(count)]
    check = 0
    for rnd in range(rounds):
        for nums in cases:
            check = (check * 31 + minimum_cost(nums) + rnd) % 1000000007
    print(f"{count} arrays of 1000 numbers, {rounds} rounds: checksum {check}")


main()
