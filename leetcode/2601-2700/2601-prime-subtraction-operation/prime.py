# LeetCode #2601: Prime Subtraction Operation -- a Python mirror of the ★
# arm (prime.kara): a sieve to 1000, the largest prime below every m, and
# the greedy from the left taking the largest prime below x - prev.
# Prints the same output as every arm.


def prime_sub_operation(nums):
    prime = [True] * 1001
    prime[0] = prime[1] = False
    for i in range(2, 1001):
        if prime[i]:
            for j in range(i * i, 1001, i):
                prime[j] = False
    largest_below = [0] * 1002
    for m in range(1, 1002):
        largest_below[m] = m - 1 if prime[m - 1] else largest_below[m - 1]
    prev = 0
    for x in nums:
        if x <= prev:
            return False
        prev = x - largest_below[x - prev]
    return True


# ---- test harness ---------------------------------------------------------

seed = 2601


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


def show(nums):
    return "[" + ", ".join(str(x) for x in nums) + "]"


def flag(b):
    return "true" if b else "false"


def main():
    fixed = [[4, 9, 6, 10], [6, 8, 11, 12], [5, 8, 3], [1], [2, 2], [3, 1], [1000, 999]]
    for nums in fixed:
        print(f"{show(nums)} -> {flag(prime_sub_operation(nums))}")
    yes = 0
    check = 0
    for _ in range(2000):
        n = next_random() % 8 + 1
        nums = [next_random() % 20 + 1 for _ in range(n)]
        answer = prime_sub_operation(nums)
        if answer:
            yes += 1
        check = (check * 3 + (2 if answer else 1)) % 1000000007
    print(f"2000 arrays of up to 8 numbers to 20: {yes} can rise, checksum {check}")
    yes = 0
    check = 0
    for _ in range(40):
        x = 0
        nums = []
        for _ in range(150):
            x = min(max(x + next_random() % 14 - 3, 1), 1000)
            nums.append(x)
        answer = prime_sub_operation(nums)
        if answer:
            yes += 1
        check = (check * 3 + (2 if answer else 1)) % 1000000007
    print(f"40 climbing arrays of 150 numbers: {yes} can rise, checksum {check}")

main()
