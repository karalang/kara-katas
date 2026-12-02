# LeetCode #1915: Number of Wonderful Substrings --
# the bench in Python: the ★ arm over 300 calls, as wonderful_substrings.kara.


def wonderful_substrings(word):
    seen = [0] * 1024
    seen[0] = 1
    mask = 0
    total = 0
    for b in word.encode():
        mask ^= 1 << (b - 97)
        total += seen[mask]
        for bit in range(10):
            total += seen[mask ^ (1 << bit)]
        seen[mask] += 1
    return total


def next_random(seed):
    seed[0] = (seed[0] * 1103515245 + 12345) % 2147483648
    return seed[0] // 65536


def main():
    seed = [1915]
    words = ["".join(chr(97 + next_random(seed) % 10) for _ in range(100000)) for _ in range(20)]
    check = 0
    for i in range(300):
        count = wonderful_substrings(words[(check + i) % 20])
        check = (check * 31 + count) % 1000000007
    print(f"300 calls: checksum {check}")


main()
