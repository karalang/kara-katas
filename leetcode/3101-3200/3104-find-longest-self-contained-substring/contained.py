# LeetCode #3104 -- the ★ arm's mirror: from each letter's first
# occurrence the substring grows right, its end pushed out to the last
# occurrence of each letter it takes in, dying on a letter seen before
# the start; each time it reaches its end it is one answer, unless it is
# the whole string.


def max_substring_length(s):
    n = len(s)
    first = [-1] * 26
    last = [-1] * 26
    for i, ch in enumerate(s):
        c = ord(ch) - 97
        if first[c] < 0:
            first[c] = i
        last[c] = i
    best = -1
    for c in range(26):
        start = first[c]
        if start < 0:
            continue
        end = last[c]
        for i in range(start, n):
            letter = ord(s[i]) - 97
            if first[letter] < start:
                break
            end = max(end, last[letter])
            if i == end and end - start + 1 < n:
                best = max(best, end - start + 1)
    return best


seed = 3104


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


def main():
    print(f"{max_substring_length('abba')} {max_substring_length('abab')} {max_substring_length('abacd')}")
    blocks = []
    for b in range(12):
        for _ in range(50):
            blocks.append(chr(97 + 2 * b + next_random() % 2))
    blocks = "".join(blocks)
    tied = blocks + blocks[0]
    print(f"{max_substring_length(blocks)} {max_substring_length(tied)}")
    total = 0
    check = 0
    for _ in range(20000):
        n = 2 + next_random() % 29
        letters = 2 + next_random() % 5
        s = "".join(chr(97 + next_random() % letters) for _ in range(n))
        length = max_substring_length(s)
        total += length
        check = (check * 31 + length + 1) % 1000000007
    print(f"20000 random strings: length sum {total}, checksum {check}")


main()
