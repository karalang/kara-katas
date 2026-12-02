# LeetCode #1963 bench: four strings of 10^6 brackets, half of each in a
# random order, drawn once; then 300 calls of the ★ arm, each on the string
# the checksum so far picks.


def min_swaps(s):
    # brackets matched greedily as they come; the closing ones left
    # unmatched, `m` of them, face `m` unmatched opening ones after them,
    # and one swap of the first such pair fixes two of each
    open_ = 0
    unmatched = 0
    for c in s:
        if c == "[":
            open_ += 1
        elif open_ > 0:
            open_ -= 1
        else:
            unmatched += 1
    return (unmatched + 1) // 2


seed = 1963


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


def random_brackets(n):
    c = ["[" if i < n // 2 else "]" for i in range(n)]
    for i in range(n - 1, 0, -1):
        j = next_random() % (i + 1)
        c[i], c[j] = c[j], c[i]
    return "".join(c)


strings = [random_brackets(1000000) for _ in range(4)]
check = 0
for _ in range(300):
    m = min_swaps(strings[check % 4])
    check = (check * 31 + m) % 1000000007
print(f"300 calls: checksum {check}")
