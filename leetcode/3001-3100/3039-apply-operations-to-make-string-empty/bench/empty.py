# LeetCode #3039: Apply Operations to Make String Empty -- the bench
# twin of empty.kara: the counts found in one pass, then a second pass
# keeps each letter of the largest count at its last place, in order.

ALPHABET = "abcdefghijklmnopqrstuvwxyz"


def last_non_empty_string(s):
    data = s.encode()
    count = [0] * 26
    last = [0] * 26
    for i, b in enumerate(data):
        count[b - ord("a")] += 1
        last[b - ord("a")] = i
    most = max(count)
    answer = []
    for i, b in enumerate(data):
        k = b - ord("a")
        if count[k] == most and last[k] == i:
            answer.append(chr(b))
    return "".join(answer)


def main():
    count, size, rounds = 10, 500000, 12
    seed = 3039

    def nr():
        nonlocal seed
        seed = (seed * 1103515245 + 12345) % 2147483648
        return seed // 65536

    cases = ["".join(ALPHABET[nr() % 26] for _ in range(size)) for _ in range(count)]
    check = 0
    for rnd in range(rounds):
        for s in cases:
            answer = last_non_empty_string(s)
            for b in answer.encode():
                check = (check * 31 + b) % 1000000007
            check = (check * 31 + len(answer) + rnd) % 1000000007
    print(f"{count} strings of {size} letters, {rounds} rounds: checksum {check}")


main()
