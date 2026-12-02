# LeetCode #2663: Lexicographically Smallest Beautiful String -- the ★ arm
# in Python, benched: the last place that can take a larger fitting letter
# takes the smallest, and every place after it the smallest that fits; the
# same workload as beautiful.kara.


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


def place(n):
    a = next_random()
    b = next_random()
    return (a * 32768 + b) % n


def main():
    n = 100000
    k = 4
    letters = []
    for i in range(n):
        c = next_random() % k
        while (i >= 1 and letters[i - 1] == c) or (i >= 2 and letters[i - 2] == c):
            c = next_random() % k
        letters.append(c)
    s = "".join(chr(ord('a') + c) for c in letters)
    check = 0
    for pass_ in range(600):
        p = place(n - 10) + 10
        tail = [ord(c) - ord('a') for c in s]
        for j in range(p, n):
            c = k - 1
            while tail[j - 1] == c or tail[j - 2] == c:
                c -= 1
            tail[j] = c
        t = "".join(chr(ord('a') + c) for c in tail)
        answer = smallest_beautiful_string(t, k)
        check = (check * 1009 + len(answer) + pass_) % 1000000007
        for j in range(0, len(answer), 1000):
            check = (check * 31 + ord(answer[j])) % 1000000007
        s = answer
    print(f"600 passes over a string of 100000 letters: checksum {check}")


main()
