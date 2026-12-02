# LeetCode #2652: Sum Multiples -- the ★ arm in Python, benched: every
# number from 1 to n, added when 3, 5 or 7 divides it, and the same
# workload as multiples.kara.

seed = 2652


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


def sum_of_multiples(n):
    total = 0
    for k in range(1, n + 1):
        if k % 3 == 0 or k % 5 == 0 or k % 7 == 0:
            total += k
    return total


def main():
    check = 0
    for q in range(600):
        hi = next_random()
        n = (hi * 32768 + next_random()) % 1000000 + 1
        check = (check * 1009 + sum_of_multiples(n) + q) % 1000000007
    print(f"600 questions of n up to 1000000: checksum {check}")


main()
