# LeetCode #2663: Lexicographically Smallest Beautiful String -- the ★ arm
# in Python: the last place that can take a larger letter fitting the two
# before it takes the smallest such, and every place after it the
# smallest letter that fits. Prints the same lines as beautiful.kara.


def fits(letters, i, c):
    return (i < 1 or letters[i - 1] != c) and (i < 2 or letters[i - 2] != c)


def smallest_beautiful_string(s, k):
    letters = [ord(c) - ord('a') for c in s]
    n = len(letters)
    i = n - 1
    while i >= 0:
        c = letters[i] + 1
        while c < k and not fits(letters, i, c):
            c += 1
        if c < k:
            letters[i] = c
            for j in range(i + 1, n):
                d = 0
                while not fits(letters, j, d):
                    d += 1
                letters[j] = d
            return "".join(chr(ord('a') + c) for c in letters)
        i -= 1
    return ""


seed = 2663


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


def beautiful(n, k):
    letters = []
    for i in range(n):
        c = next_random() % k
        while (i >= 1 and letters[i - 1] == c) or (i >= 2 and letters[i - 2] == c):
            c = next_random() % k
        letters.append(c)
    return "".join(chr(ord('a') + c) for c in letters)


def main():
    fixed = [("abcz", 26), ("dc", 4), ("a", 4), ("d", 4), ("abdc", 4), ("cdba", 4), ("dcbadcb", 4)]
    for s, k in fixed:
        print(f'{s} {k} -> "{smallest_beautiful_string(s, k)}"')
    for count, most in [(2000, 8), (3, 2000)]:
        none = length = check = 0
        for t in range(count):
            n = most if count == 3 else next_random() % most + 1
            k = [4, 5, 26][t] if count == 3 else next_random() % 3 + 4
            s = beautiful(n, k)
            answer = smallest_beautiful_string(s, k)
            if answer == "":
                none += 1
            length += len(answer)
            for c in answer:
                check = (check * 31 + ord(c)) % 1000000007
            check = (check * 1009 + 7) % 1000000007
        print(f"{count} strings of up to {most} letters: {none} with none, length {length}, checksum {check}")


main()
