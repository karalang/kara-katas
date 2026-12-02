# LeetCode #3029: Minimum Time to Revert Word to Initial State I -- the
# Python mirror of revert.kara: the first t whose rest after t * k
# letters is the word's own start, or which leaves nothing.


def minimum_time_to_initial_state(word, k):
    letters = list(word)
    n = len(letters)
    t = 1
    while t * k < n and letters[t * k:] != letters[:n - t * k]:
        t += 1
    return t


def main():
    first = minimum_time_to_initial_state("abacaba", 3)
    second = minimum_time_to_initial_state("abacaba", 4)
    third = minimum_time_to_initial_state("abcbabcd", 2)
    print(f"{first} {second} {third}")
    same = "a" * 50
    turns = "ab" * 25
    five = "abcde" * 10
    long_line = [
        minimum_time_to_initial_state(same, 1),
        minimum_time_to_initial_state(turns, 1),
        minimum_time_to_initial_state(five, 3),
    ]
    print(f"{long_line[0]} {long_line[1]} {long_line[2]}")
    seed = 3029

    def nr():
        nonlocal seed
        seed = (seed * 1103515245 + 12345) % 2147483648
        return seed // 65536

    letters = "abcdefghijklmnopqrstuvwxyz"
    total = 0
    check = 0
    for _ in range(20000):
        alphabet = [1, 2, 26][nr() % 3]
        n = 1 + nr() % 50
        word = "".join(letters[nr() % alphabet] for _ in range(n))
        k = 1 + nr() % n
        time = minimum_time_to_initial_state(word, k)
        total += time
        check = (check * 31 + time) % 1000000007
    print(f"20000 random words: total time {total}, checksum {check}")


main()
