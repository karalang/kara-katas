# LeetCode #3226 -- a change only clears a 1 bit of n, so k must sit
# inside n (n & k == k), and then every bit of n that k lacks is one
# change: the set bits of n ^ k. O(1)


def min_changes(n, k):
    return bin(n ^ k).count("1") if n & k == k else -1


def next_random(seed):
    seed[0] = (seed[0] * 1103515245 + 12345) % 2147483648
    return seed[0] // 65536


def main():
    seed = [3226]
    pairs = []
    for _ in range(100000):
        a = next_random(seed)
        n = 1 + (a * 32768 + next_random(seed)) % 1000000
        a = next_random(seed)
        k = 1 + (a * 32768 + next_random(seed)) % 1000000
        if next_random(seed) % 2 == 0:
            k = max(n & k, 1)
        pairs.append((n, k))
    total = 0
    check = 0
    for _ in range(200):
        for n, k in pairs:
            c = min_changes(n, k)
            total += c
            check = (check * 31 + c + 2) % 1000000007
    print(f"100000 pairs, 200 rounds: answer sum {total}, checksum {check}")


main()
