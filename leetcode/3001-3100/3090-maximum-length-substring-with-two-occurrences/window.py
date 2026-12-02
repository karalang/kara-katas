# LeetCode #3090 -- the ★ arm's mirror: a sliding window with counts in a
# list of 26; while the new letter has three copies, the window gives
# up its first letter.


def maximum_length_substring(s):
    data = s.encode()
    counts = [0] * 26
    left = 0
    best = 0
    for right in range(len(data)):
        c = data[right] - 97
        counts[c] += 1
        while counts[c] > 2:
            counts[data[left] - 97] -= 1
            left += 1
        best = max(best, right - left + 1)
    return best


def main():
    print(f"{maximum_length_substring('bcbbbcba')} {maximum_length_substring('aaaa')}")
    letters = "abcdefghijklmnopqrstuvwxyz"
    cycling = "".join(letters[i % 26] for i in range(100000))
    same = "q" * 100000
    print(f"{maximum_length_substring(cycling)} {maximum_length_substring(same)}")
    seed = 3090

    def nr():
        nonlocal seed
        seed = (seed * 1103515245 + 12345) % 2147483648
        return seed // 65536

    total = 0
    check = 0
    for _ in range(20000):
        size = [2, 5, 26][nr() % 3]
        n = 1 + nr() % 60
        s = "".join(letters[nr() % size] for _ in range(n))
        length = maximum_length_substring(s)
        total += length
        check = (check * 31 + length) % 1000000007
    print(f"20000 random strings: length sum {total}, checksum {check}")


main()
