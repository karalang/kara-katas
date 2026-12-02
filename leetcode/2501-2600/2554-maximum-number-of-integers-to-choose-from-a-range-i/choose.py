# LeetCode #2554: Maximum Number of Integers to Choose From a Range I --
# Python mirror of the ★ arm (choose.kara): the smallest allowed integers
# taken while the sum stays within maxSum.


def max_count(banned, n, max_sum):
    barred = set(banned)
    total = 0
    count = 0
    for i in range(1, n + 1):
        if i in barred:
            continue
        if total + i > max_sum:
            break
        total += i
        count += 1
    return count


seed = 2554


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


def wide_random():
    a = next_random()
    return a * 32768 + next_random()


fixed = [
    ([1, 6, 5], 5, 6),
    ([1, 2, 3, 4, 5, 6, 7], 8, 1),
    ([11], 7, 50),
    ([1], 1, 1),
    ([2, 2, 3], 10, 1000000000),
    ([10000], 10000, 1000000000),
    ([5, 1], 4, 2),
]
for banned, n, max_sum in fixed:
    print(f"banned [{', '.join(map(str, banned))}], n = {n}, maxSum = {max_sum} -> {max_count(banned, n, max_sum)}")
for count, most in [(2000, 20), (20, 1000)]:
    total = 0
    check = 0
    for c in range(count):
        n = next_random() % most + 1
        b = next_random() % (n + 1) + 1
        banned = [next_random() % (n + 5) + 1 for _ in range(b)]
        max_sum = wide_random() % 1000000000 + 1 if c % 4 == 3 else next_random() % (n * n) + 1
        answer = max_count(banned, n, max_sum)
        total += answer
        check = (check * 31 + answer) % 1000000007
    print(f"{count} cases with n to {most}: total {total}, checksum {check}")
