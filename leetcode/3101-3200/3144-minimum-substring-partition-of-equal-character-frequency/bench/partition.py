# LeetCode #3144 -- the ★ arm's mirror: the fewest pieces for each
# prefix, the last piece grown leftwards with its counts, largest count
# and distinct letters kept; it is balanced exactly when the largest
# count times the distinct letters is its length.


def minimum_substrings_in_partition(s):
    n = len(s)
    fewest = [n] * (n + 1)
    fewest[0] = 0
    for end in range(1, n + 1):
        counts = [0] * 26
        largest = 0
        distinct = 0
        start = end
        while start > 0:
            start -= 1
            letter = ord(s[start]) - ord('a')
            if counts[letter] == 0:
                distinct += 1
            counts[letter] += 1
            largest = max(largest, counts[letter])
            if largest * distinct == end - start:
                fewest[end] = min(fewest[end], fewest[start] + 1)
    return fewest[n]


seed = 3144


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


def main():
    texts = []
    for letters in range(1, 11):
        texts.append(''.join(chr(ord('a') + next_random() % letters) for _ in range(1000)))
    check = 0
    for _ in range(5):
        for s in texts:
            check = (check * 31 + minimum_substrings_in_partition(s)) % 1000000007
    print(f"10 strings of 1000 letters, 5 rounds: checksum {check}")


main()
