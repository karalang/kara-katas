# LeetCode #2697: Lexicographically Smallest Palindrome -- the ★ arm in
# Python, benched: two indices walk in from the ends and each mirrored
# pair becomes the smaller letter, the same workload as palindrome.kara.


def make_smallest_palindrome(s):
    letters = list(s)
    i = 0
    j = len(letters) - 1
    while i < j:
        m = min(letters[i], letters[j])
        letters[i] = m
        letters[j] = m
        i += 1
        j -= 1
    return "".join(letters)


seed = 2697


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


def place(n):
    a = next_random()
    b = next_random()
    return (a * 32768 + b) % n


def main():
    # 100000 random letters built once; then 1000 passes, each changing
    # 1000 letters and asking, 100 letters of every answer at places the
    # generator picks and the pass folded into the checksum
    n = 100000
    alphabet = "abcdefghijklmnopqrstuvwxyz"
    letters = [alphabet[place(26)] for _ in range(n)]
    check = 0
    for p in range(1000):
        for _ in range(1000):
            k = place(n)
            letters[k] = alphabet[place(26)]
        answer = make_smallest_palindrome("".join(letters))
        for _ in range(100):
            check = (check * 31 + ord(answer[place(n)])) % 1000000007
        check = (check + p) % 1000000007
    print(f"1000 passes over {n} letters: checksum {check}")


main()
