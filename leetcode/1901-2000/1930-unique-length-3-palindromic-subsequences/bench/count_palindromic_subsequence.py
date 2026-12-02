# LeetCode #1930: Unique Length-3 Palindromic Subsequences -- bench: the ★
# arm over 20 strings of 10^5 letters built once, 150 calls


def count_palindromic_subsequence(s):
    first = [-1] * 26
    last = [-1] * 26
    for i, ch in enumerate(s):
        c = ord(ch) - 97
        if first[c] == -1:
            first[c] = i
        last[c] = i
    count = 0
    for c in range(26):
        if first[c] != -1 and last[c] - first[c] >= 2:
            middle = [False] * 26
            for i in range(first[c] + 1, last[c]):
                middle[ord(s[i]) - 97] = True
            count += sum(middle)
    return count


seed = [1930]


def next_random():
    seed[0] = (seed[0] * 1103515245 + 12345) % 2147483648
    return seed[0] // 65536


def main():
    texts = ["".join(chr(97 + next_random() % 26) for _ in range(100000)) for _ in range(20)]
    check = 0
    for i in range(150):
        got = count_palindromic_subsequence(texts[(check + i) % 20])
        check = (check * 31 + got + i) % 1000000007
    print(f"150 calls: checksum {check}")


main()
