# LeetCode #1945: Sum of Digits of String After Convert -- the bench in Python


def get_lucky(s, k):
    total = 0
    for b in s:
        p = b - 96
        total += p // 10 + p % 10
    for _ in range(1, k):
        nxt = 0
        while total > 0:
            nxt += total % 10
            total //= 10
        total = nxt
    return total


seed = 1945


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


words = []
for _ in range(10):
    words.append(bytes(97 + next_random() % 26 for _ in range(100)))
check = 0
for _ in range(1000000):
    check = (check * 31 + get_lucky(words[check % 10], 1 + check % 10) + 1) % 1000000007
print(f"1000000 calls: checksum {check}")
