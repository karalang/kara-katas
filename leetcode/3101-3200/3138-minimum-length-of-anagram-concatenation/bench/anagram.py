# LeetCode #3138 -- the ★ arm's mirror: the divisors of n tried from the
# smallest, every block's letter counts compared with the first block's.


def min_anagram_length(s):
    letters = [ord(c) - 97 for c in s]
    n = len(letters)
    for length in range(1, n + 1):
        if n % length != 0:
            continue
        first = [0] * 26
        for i in range(length):
            first[letters[i]] += 1
        fits = True
        start = length
        while fits and start < n:
            block = [0] * 26
            for i in range(start, start + length):
                block[letters[i]] += 1
            fits = block == first
            start += length
        if fits:
            return length
    return n


seed = 3138


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


def anagrams(length, copies, letters):
    t = [chr(97 + next_random() % letters) for _ in range(length)]
    out = []
    for _ in range(copies):
        copy = t[:]
        for i in range(length - 1, 0, -1):
            j = next_random() % (i + 1)
            copy[i], copy[j] = copy[j], copy[i]
        out.extend(copy)
    return "".join(out)


def main():
    lengths = [1, 2, 4, 5, 8, 10, 20, 25, 40, 100, 1000, 50000]
    strings = [anagrams(length, 100000 // length, 3) for length in lengths]
    check = 0
    for _ in range(30):
        for s in strings:
            check = (check * 31 + min_anagram_length(s)) % 1000000007
    print(f"12 strings of 100000 letters, 30 rounds: checksum {check}")


main()
