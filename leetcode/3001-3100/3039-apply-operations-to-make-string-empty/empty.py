# LeetCode #3039: Apply Operations to Make String Empty -- the Python
# mirror of empty.kara: the counts found in one pass, then a second
# pass keeps each letter of the largest count at its last place, in
# order.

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
    print(f"{last_non_empty_string('aabcbbca')} {last_non_empty_string('abcd')}")
    cycle = "".join(ALPHABET[i % 26] for i in range(500000))
    print(f"{last_non_empty_string(cycle)} {last_non_empty_string('z' * 500000)}")
    seed = 3039

    def nr():
        nonlocal seed
        seed = (seed * 1103515245 + 12345) % 2147483648
        return seed // 65536

    total = check = 0
    for _ in range(20000):
        letters = [2, 5, 26][nr() % 3]
        n = 1 + nr() % [5, 50, 500][nr() % 3]
        s = "".join(ALPHABET[nr() % letters] for _ in range(n))
        answer = last_non_empty_string(s)
        total += len(answer)
        for b in answer.encode():
            check = (check * 31 + b) % 1000000007
        check = (check * 31 + len(answer)) % 1000000007
    print(f"20000 random strings: {total} letters left, checksum {check}")


main()
