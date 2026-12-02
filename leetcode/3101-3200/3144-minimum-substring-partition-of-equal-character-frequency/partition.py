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


def draw_text(n, letters):
    return ''.join(chr(ord('a') + next_random() % letters) for _ in range(n))


def main():
    first = minimum_substrings_in_partition("fabccddg")
    second = minimum_substrings_in_partition("abababaccddb")
    print(f"{first} {second}")
    pair = draw_text(1000, 2)
    every = draw_text(1000, 26)
    cycle = ''.join(chr(ord('a') + i % 3) for i in range(999)) + 'a'
    print(f"1000 letters: {minimum_substrings_in_partition(pair)} {minimum_substrings_in_partition(every)} {minimum_substrings_in_partition(cycle)}")
    check = 0
    total = 0
    for _ in range(3000):
        n = 1 + next_random() % 12
        letters = 1 + next_random() % 4
        got = minimum_substrings_in_partition(draw_text(n, letters))
        total += got
        check = (check * 31 + got) % 1000000007
    print(f"3000 random strings: {total} pieces in all, checksum {check}")


main()
