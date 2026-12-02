# LeetCode #3146 -- the ★ arm's mirror: each letter's place in s noted
# in an array of 26, then t walked once, summing how far each letter
# moved.


def find_permutation_difference(s, t):
    place = [0] * 26
    for i, c in enumerate(s):
        place[ord(c) - ord('a')] = i
    total = 0
    for j, c in enumerate(t):
        total += abs(place[ord(c) - ord('a')] - j)
    return total



seed = 3146


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


def shuffled(letters):
    out = list(letters)
    i = len(out)
    while i > 1:
        j = next_random() % i
        i -= 1
        out[i], out[j] = out[j], out[i]
    return out


def main():
    every = [chr(ord('a') + i) for i in range(26)]
    pairs = []
    for _ in range(10000):
        s = ''.join(shuffled(every))
        t = ''.join(shuffled(every))
        pairs.append((s, t))
    check = 0
    for _ in range(100):
        for s, t in pairs:
            check = (check * 31 + find_permutation_difference(s, t)) % 1000000007
    print(f"10000 pairs of 26 letters, 100 rounds: checksum {check}")


main()
