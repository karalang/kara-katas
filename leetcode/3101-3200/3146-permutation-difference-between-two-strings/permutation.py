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
    first = find_permutation_difference("abc", "bac")
    second = find_permutation_difference("abcde", "edbac")
    alphabet = ''.join(chr(ord('a') + i) for i in range(26))
    print(f"{first} {second} {find_permutation_difference(alphabet, alphabet[::-1])}")
    every = [chr(ord('a') + i) for i in range(26)]
    check = 0
    total = 0
    for _ in range(3000):
        n = 1 + next_random() % 26
        chosen = shuffled(every)[:n]
        s = ''.join(chosen)
        t = ''.join(shuffled(chosen))
        got = find_permutation_difference(s, t)
        total += got
        check = (check * 31 + got) % 1000000007
    print(f"3000 random cases: difference sum {total}, checksum {check}")


main()
