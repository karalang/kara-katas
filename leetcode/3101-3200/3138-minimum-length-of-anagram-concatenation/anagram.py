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
    print(f"{min_anagram_length('abba')} {min_anagram_length('cdef')}")
    s1 = anagrams(1, 100000, 26)
    s40 = anagrams(40, 2500, 3)
    s50000 = anagrams(50000, 2, 26)
    print(f"{min_anagram_length(s1)} {min_anagram_length(s40)} {min_anagram_length(s50000)}")
    total = 0
    check = 0
    for _ in range(2000):
        length = 1 + next_random() % 6
        copies = 1 + next_random() % 6
        letters = 1 + next_random() % 3
        s = anagrams(length, copies, letters)
        shortest = min_anagram_length(s)
        total += shortest
        check = (check * 31 + shortest) % 1000000007
    print(f"2000 random strings: length sum {total}, checksum {check}")


main()
