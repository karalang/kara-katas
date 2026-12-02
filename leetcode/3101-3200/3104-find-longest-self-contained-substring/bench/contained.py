# LeetCode #3104 bench -- the ★ arm's mirror: from each letter's first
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
    count, size = 24, 240000
    cases = []
    for r in range(count):
        # 12 blocks, block b of the letters 2b and 2b + 1, and string r
        # with a letter of block r % 12 written once more at the end
        letters = []
        for b in range(12):
            for _ in range(size // 12):
                letters.append(chr(97 + 2 * b + next_random() % 2))
        letters.append(chr(97 + 2 * (r % 12)))
        cases.append("".join(letters))
    check = 0
    for s in cases:
        check = (check * 31 + max_substring_length(s) + 1) % 1000000007
    print(f"{count} strings of {size + 1} letters: checksum {check}")


main()
