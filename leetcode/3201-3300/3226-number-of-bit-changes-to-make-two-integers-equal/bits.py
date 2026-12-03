# LeetCode #3226 -- a change only clears a 1 bit of n, so k must sit
# inside n (n & k == k), and then every bit of n that k lacks is one
# change: the set bits of n ^ k. O(1)


def min_changes(n, k):
    return bin(n ^ k).count("1") if n & k == k else -1


def next_random(seed):
    seed[0] = (seed[0] * 1103515245 + 12345) % 2147483648
    return seed[0] // 65536


def main():
    cases = [(13, 4), (21, 21), (14, 13), (1, 1), (1000000, 1), (524287, 1)]
    answers = [min_changes(n, k) for n, k in cases]
    print("[" + ", ".join(map(str, answers)) + "]")
    never = 0
    changes = 0
    check = 0
    for n in range(1, 301):
        for k in range(1, 301):
            c = min_changes(n, k)
            if c < 0:
                never += 1
            else:
                changes += c
            check = (check * 31 + c + 2) % 1000000007
    print(f"n and k of 1 to 300: {never} cannot be made, {changes} changes, checksum {check}")
    seed = [3226]
    total = 0
    mixed = 0
    for _ in range(3000):
        a = next_random(seed)
        n = 1 + (a * 32768 + next_random(seed)) % 1000000
        a = next_random(seed)
        k = 1 + (a * 32768 + next_random(seed)) % 1000000
        if next_random(seed) % 2 == 0:
            k = max(n & k, 1)
        c = min_changes(n, k)
        total += c
        mixed = (mixed * 31 + c * 7 + n % 1000) % 1000000007
    print(f"3000 random pairs: answer sum {total}, checksum {mixed}")


main()
