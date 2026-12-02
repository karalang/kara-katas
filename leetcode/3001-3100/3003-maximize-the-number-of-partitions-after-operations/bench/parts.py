# LeetCode #3003: Maximize the Number of Partitions After Operations --
# the bench: 200 strings of 10^4 letters, LeetCode's most, from 3, 6 or
# 26 letters with k 1 to 26, answered 20 times by ★.


def scan(letters, k):
    states = []
    closed = mask = size = 0
    for x in letters:
        states.append((closed, mask, size))
        bit = 1 << x
        if mask & bit == 0:
            if size == k:
                closed += 1
                mask = 0
                size = 0
            mask |= bit
            size += 1
    return states


def max_partitions_after_operations(s, k):
    letters = [ord(c) - 97 for c in s]
    n = len(letters)
    left = scan(letters, k)
    right = scan(letters[::-1], k)
    best = 0
    for i in range(n):
        left_closed, left_mask, left_size = left[i]
        right_closed, right_mask, right_size = right[n - 1 - i]
        joined = bin(left_mask | right_mask).count("1")
        pieces = left_closed + right_closed + 2
        if left_size == k and right_size == k and joined < 26:
            pieces += 1
        elif min(joined + 1, 26) <= k:
            pieces -= 1
        best = max(best, pieces)
    return best


SEED = [3003]


def next_random():
    SEED[0] = (SEED[0] * 1103515245 + 12345) % 2147483648
    return SEED[0] // 65536


def main():
    count, rounds = 200, 20
    cases = []
    for _ in range(count):
        alphabet = [3, 6, 26][next_random() % 3]
        s = "".join(chr(97 + next_random() % alphabet) for _ in range(10000))
        k = 1 + next_random() % 26
        cases.append((s, k))
    check = 0
    for rnd in range(rounds):
        for s, k in cases:
            check = (check * 31 + max_partitions_after_operations(s, k) + rnd) % 1000000007
    print(f"{count} strings of 10000 letters, {rounds} rounds: checksum {check}")


main()
