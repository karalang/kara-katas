# LeetCode #2000: Reverse Prefix of Word -- bench, the ★ arm in Python


def reverse_prefix(word, ch):
    letters = list(word)
    if ch in letters:
        i, j = 0, letters.index(ch)
        while i < j:
            letters[i], letters[j] = letters[j], letters[i]
            i += 1
            j -= 1
    return "".join(letters)


seed = 2000


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


def main():
    alphabet = "abcdefghijklmnopqrstuvwxyz"
    words = ["".join(alphabet[next_random() % 26] for _ in range(250)) for _ in range(10)]
    check = 0
    for _ in range(1000000):
        got = reverse_prefix(words[check % 10], alphabet[check % 26])
        check = (check * 31 + ord(got[check % 250])) % 1000000007
    print(f"1000000 calls: checksum {check}")


if __name__ == "__main__":
    main()
