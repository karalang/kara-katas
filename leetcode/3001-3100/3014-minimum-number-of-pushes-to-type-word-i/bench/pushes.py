# LeetCode #3014: Minimum Number of Pushes to Type Word I -- the bench
# twin of pushes.kara: the i-th letter, from 0, costs i // 8 + 1 pushes.


def minimum_pushes(word):
    return sum(i // 8 + 1 for i in range(len(word)))


def main():
    count, rounds = 200000, 20
    alphabet = "abcdefghijklmnopqrstuvwxyz"
    seed = 3014
    words = []
    for _ in range(count):
        seed = (seed * 1103515245 + 12345) % 2147483648
        start = (seed // 65536) % 26
        seed = (seed * 1103515245 + 12345) % 2147483648
        n = 1 + (seed // 65536) % 26
        words.append("".join(alphabet[(start + i) % 26] for i in range(n)))
    check = 0
    for rnd in range(rounds):
        for word in words:
            check = (check * 31 + minimum_pushes(word) + rnd) % 1000000007
    print(f"{count} words, {rounds} rounds: checksum {check}")


main()
