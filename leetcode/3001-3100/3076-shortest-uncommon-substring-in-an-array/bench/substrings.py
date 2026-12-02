# LeetCode #3076 bench -- the ★ arm: each word's substrings by length,
# shortest first, and at the first length where any is found in no
# other word, the smallest of those.


def shortest_substrings(arr):
    answer = []
    for i, word in enumerate(arr):
        found = ""
        for length in range(1, len(word) + 1):
            for start in range(len(word) - length + 1):
                piece = word[start:start + length]
                elsewhere = any(j != i and piece in other for j, other in enumerate(arr))
                if not elsewhere and (found == "" or piece < found):
                    found = piece
            if found != "":
                break
        answer.append(found)
    return answer


def main():
    count, size, length, rounds = 100, 100, 20, 3
    letters = "abcd"
    seed = 3076

    def nr():
        nonlocal seed
        seed = (seed * 1103515245 + 12345) % 2147483648
        return seed // 65536

    cases = []
    for _ in range(count):
        cases.append(["".join(letters[nr() % 4] for _ in range(length)) for _ in range(size)])
    check = 0
    for rnd in range(rounds):
        for arr in cases:
            for answer in shortest_substrings(arr):
                for b in answer.encode():
                    check = (check * 131 + b) % 1000000007
                check = (check * 131 + 1 + rnd) % 1000000007
    print(f"{count} arrays of {size} words of {length} letters, {rounds} rounds: checksum {check}")


main()
