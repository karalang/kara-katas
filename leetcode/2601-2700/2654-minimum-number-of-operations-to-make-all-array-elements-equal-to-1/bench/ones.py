# LeetCode #2654: Minimum Number of Operations to Make All Array Elements
# Equal to 1 -- the ★ arm, benched (Python mirror of ones.kara).
import sys


def gcd(a, b):
    while b != 0:
        a, b = b, a % b
    return a


def min_operations(nums):
    n = len(nums)
    ones = 0
    for v in nums:
        if v == 1:
            ones += 1
    if ones > 0:
        return n - ones
    best = n + 1
    for i in range(n):
        g = nums[i]
        for j in range(i + 1, n):
            g = gcd(g, nums[j])
            if g == 1:
                if j - i + 1 < best:
                    best = j - i + 1
                break
    if best > n:
        return -1
    return best - 1 + n - 1


seed = 2654


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


def multiple(d):
    return d * ((next_random() * 32768 + next_random()) % (1000000 // d) + 1)


def main():
    n = 3000
    nums = [multiple(30) for _ in range(n)]
    check = 0
    for p in range(40):
        for _ in range(2):
            i = (next_random() * 32768 + next_random()) % n
            d = [6, 10, 15][next_random() % 3]
            nums[i] = multiple(d)
        for _ in range(2):
            i = (next_random() * 32768 + next_random()) % n
            nums[i] = multiple(30)
        answer = min_operations(nums)
        if len(sys.argv) > 1:
            print(answer)
        check = (check * 1009 + answer + 1 + p) % 1000000007
    print(f"40 passes over 3000 numbers: checksum {check}")


main()
