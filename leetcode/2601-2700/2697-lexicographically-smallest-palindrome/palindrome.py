# LeetCode #2697: Lexicographically Smallest Palindrome -- mirror of the ★
# arm, palindrome.kara. Each pair of mirrored letters takes the smaller.


def make_smallest_palindrome(s):
    letters = list(s)
    i, j = 0, len(letters) - 1
    while i < j:
        m = min(letters[i], letters[j])
        letters[i] = letters[j] = m
        i += 1
        j -= 1
    return "".join(letters)


seed = 2697


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


def main():
    for s in ["egcfe", "abcd", "seven", "a", "zyxwv", "racecar"]:
        print(f"{s} -> {make_smallest_palindrome(s)}")
    alphabet = "abcdefghijklmnopqrstuvwxyz"
    for count, most, letters in [(2000, 12, 5), (3, 1000, 26)]:
        changed = check = 0
        for _ in range(count):
            n = most if count == 3 else next_random() % most + 1
            s = "".join(alphabet[next_random() % letters] for _ in range(n))
            p = make_smallest_palindrome(s)
            for a, b in zip(s, p):
                if a != b:
                    changed += 1
                check = (check * 31 + ord(b)) % 1000000007
        print(f"{count} strings of up to {most} letters: {changed} changed, checksum {check}")


main()
