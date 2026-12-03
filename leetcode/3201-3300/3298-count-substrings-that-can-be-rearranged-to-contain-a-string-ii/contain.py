# LeetCode #3298 -- Python mirror of contain.kara: counted by the end of
# the window; `short` counts the letters whose copies the window still
# lacks, and once none is short the start is pushed right until one is.


def valid_substring_count(word1, word2):
    lack = [0] * 26
    for c in word2.encode():
        lack[c - 97] += 1
    short = sum(1 for l in lack if l > 0)
    text = word1.encode()
    start = 0
    count = 0
    for c in text:
        c -= 97
        lack[c] -= 1
        if lack[c] == 0:
            short -= 1
        while short == 0:
            first = text[start] - 97
            lack[first] += 1
            if lack[first] > 0:
                short += 1
            start += 1
        count += start
    return count


seed = 0


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


def text_of(length, letters):
    return "".join(chr(97 + next_random() % letters) for _ in range(length))


def show(values):
    return "[" + ", ".join(str(v) for v in values) + "]"


def main():
    global seed
    examples = [("bcca", "abc"), ("abcabc", "abc"), ("abcabc", "aaabc"), ("ab", "abc"), ("aaaa", "a")]
    print(show([valid_substring_count(w1, w2) for w1, w2 in examples]))
    seed = 3298
    text = text_of(1000000, 3)
    short = text_of(10, 3)
    long = text_of(10000, 3)
    big = [
        valid_substring_count(text, short),
        valid_substring_count(text, long),
        valid_substring_count("a" * 1000000, "a" * 10000),
    ]
    print(show(big))
    total = 0
    check = 0
    for _ in range(2000):
        n = 1 + next_random() % 12
        word1 = text_of(n, 3)
        m = 1 + next_random() % 4
        word2 = text_of(m, 3)
        count = valid_substring_count(word1, word2)
        total += count
        check = (check * 31 + count) % 1000000007
    print(f"2000 random cases: substring sum {total}, checksum {check}")


main()
