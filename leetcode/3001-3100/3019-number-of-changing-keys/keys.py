# LeetCode #3019 -- the ★ arm's mirror: the string lowered once, and every
# pair of neighbours that differ counted.


def count_key_changes(s):
    b = s.lower().encode()
    return sum(1 for i in range(1, len(b)) if b[i] != b[i - 1])


def main():
    first = count_key_changes("aAbBcC")
    second = count_key_changes("AaAaAaaA")
    print(f"{first} {second}")
    zigzag = "aB" * 50
    same = "".join("zZ" if i % 2 == 0 else "Zz" for i in range(50))
    print(f"{count_key_changes(zigzag)} {count_key_changes(same)}")
    lower = "abcdefghijklmnopqrstuvwxyz"
    upper = lower.upper()
    seed = 3019

    def nr():
        nonlocal seed
        seed = (seed * 1103515245 + 12345) % 2147483648
        return seed // 65536

    total = 0
    check = 0
    for _ in range(20000):
        n = 1 + nr() % 100
        span = [2, 3, 26][nr() % 3]
        letters = []
        for _ in range(n):
            k = nr() % span
            letters.append(lower[k] if nr() % 2 == 0 else upper[k])
        changes = count_key_changes("".join(letters))
        total += changes
        check = (check * 31 + changes) % 1000000007
    print(f"20000 random strings: {total} changes, checksum {check}")


main()
