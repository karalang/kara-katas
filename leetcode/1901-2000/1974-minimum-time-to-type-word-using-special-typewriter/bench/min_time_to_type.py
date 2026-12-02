# LeetCode #1974 bench: 100 words of 100 random letters drawn once; then
# 1.5 * 10^6 calls of the ★ arm, each on the word the checksum so far picks.


def min_time_to_type(word):
    # the pointer turned the shorter way round the circle from each letter
    # to the next, starting at `a`, and one second to type each letter
    at = "a"
    seconds = 0
    for c in word:
        d = abs(ord(c) - ord(at))
        seconds += min(d, 26 - d) + 1
        at = c
    return seconds


seed = 1974


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


words = ["".join(chr(ord("a") + next_random() % 26) for _ in range(100)) for _ in range(100)]
check = 0
for _ in range(1500000):
    check = (check * 31 + min_time_to_type(words[check % 100])) % 1000000007
print(f"1500000 calls: checksum {check}")
