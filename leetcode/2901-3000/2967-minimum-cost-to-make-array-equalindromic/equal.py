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
    print(f"{minimum_cost([1, 2, 3, 4, 5])} {minimum_cost([10, 12, 13, 14, 15])} {minimum_cost([22, 33, 22, 33, 22])}")
    big = [1 + (next_random() * 32768 + next_random()) % 1000000000 for _ in range(100000)]
    tops = [1000000000] * 100000
    print(f"{minimum_cost(big)} {minimum_cost(tops)}")
    total = 0
    check = 0
    for _ in range(2000):
        n = 1 + next_random() % 60
        top = [100, 100000, 1000000000][next_random() % 3]
        nums = [1 + (next_random() * 32768 + next_random()) % top for _ in range(n)]
        found = minimum_cost(nums)
        total += found
        check = (check * 31 + found) % 1000000007
    print(f"2000 random cases: {total} total cost, checksum {check}")


main()
