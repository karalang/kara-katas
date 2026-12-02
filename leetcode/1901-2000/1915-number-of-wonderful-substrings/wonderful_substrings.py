# LeetCode #1915: Number of Wonderful Substrings --
# the ★ arm in Python


def wonderful_substrings(word):
    seen = [0] * 1024
    seen[0] = 1
    mask = 0
    total = 0
    for b in word.encode():
        mask ^= 1 << (b - ord("a"))
        total += seen[mask]
        for bit in range(10):
            total += seen[mask ^ (1 << bit)]
        seen[mask] += 1
    return total


def next_random(seed):
    seed[0] = (seed[0] * 1103515245 + 12345) % 2147483648
    return seed[0] // 65536


def word_of(seed, n, letters):
    return "".join(chr(ord("a") + next_random(seed) % letters) for _ in range(n))


def main():
    print(f"{wonderful_substrings('aba')} {wonderful_substrings('aabb')} {wonderful_substrings('he')}")
    edges = ["a", "aa", "ab", "abc", "jjjj", "abcdefghij", "abcdefghijjihgfedcba"]
    print(" ".join(str(wonderful_substrings(e)) for e in edges))
    seed = [1915]
    wild = word_of(seed, 100000, 10)
    same = "a" * 100000
    pairs = "ab" * 50000
    every_letter = "abcdefghij" * 10000
    print(f"the most: {wonderful_substrings(wild)} {wonderful_substrings(same)} {wonderful_substrings(pairs)} {wonderful_substrings(every_letter)}")
    every = 0
    check = 0
    for _ in range(3000):
        n = 1 + next_random(seed) % 12
        word = word_of(seed, n, 3)
        count = wonderful_substrings(word)
        if count == n * (n + 1) // 2:
            every += 1
        check = (check * 31 + count) % 1000000007
    print(f"3000 random cases: {every} where every substring is wonderful, checksum {check}")


main()
