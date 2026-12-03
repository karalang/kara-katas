# LeetCode #3223 -- count each letter: an operation removes two copies
# of one letter and keeps a third between them, so a letter seen c
# times can be brought down to 1 when c is odd and to 2 when c is even
# and not zero, and no lower. The counts kept in a list of 26. O(n)


def minimum_length(s):
    counts = [0] * 26
    for c in s:
        counts[ord(c) - ord("a")] += 1
    return sum(0 if c == 0 else 1 if c % 2 == 1 else 2 for c in counts)


def next_random(seed):
    seed[0] = (seed[0] * 1103515245 + 12345) % 2147483648
    return seed[0] // 65536


def letters(count, alphabet, seed):
    return "".join(chr(97 + next_random(seed) % alphabet) for _ in range(count))


def main():
    seed = [3223]
    strings = []
    for _ in range(20):
        alphabet = 1 + next_random(seed) % 26
        strings.append(letters(200000, alphabet, seed))
    total = 0
    check = 0
    for _ in range(10):
        for s in strings:
            length = minimum_length(s)
            total += length
            check = (check * 31 + length) % 1000000007
    print(f"20 strings of 200000 letters, 10 rounds: length sum {total}, checksum {check}")


main()
