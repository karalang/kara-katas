# LeetCode #3003: Maximize the Number of Partitions After Operations --
# the mirror of parts.kara: the greedy cut scanned from each end, and
# each place's two open pieces joined through it.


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


SEED = [0]


def next_random():
    SEED[0] = (SEED[0] * 1103515245 + 12345) % 2147483648
    return SEED[0] // 65536


def some_string(n, alphabet, stay):
    out = []
    c = 0
    for i in range(n):
        if i == 0 or next_random() % 10 >= stay:
            c = next_random() % alphabet
        out.append(chr(97 + c))
    return "".join(out)


def main():
    first = max_partitions_after_operations("accca", 2)
    second = max_partitions_after_operations("aabaab", 3)
    third = max_partitions_after_operations("xxyz", 1)
    print(f"{first} {second} {third}")
    same = "q" * 200
    cycle = "".join(chr(97 + i % 26) for i in range(200))
    print(f"{max_partitions_after_operations(same, 1)} {max_partitions_after_operations(same, 2)} {max_partitions_after_operations(cycle, 1)} {max_partitions_after_operations(cycle, 2)} {max_partitions_after_operations(cycle, 26)}")
    SEED[0] = 3003
    total = 0
    check = 0
    for _ in range(1000):
        n = 1 + next_random() % 40
        alphabet = [1, 2, 3, 26][next_random() % 4]
        stay = next_random() % 10
        s = some_string(n, alphabet, stay)
        k = [1, 2, 3, 4, 26][next_random() % 5]
        parts = max_partitions_after_operations(s, k)
        total += parts
        check = (check * 31 + parts) % 1000000007
    print(f"1000 random strings: pieces {total}, checksum {check}")


main()
