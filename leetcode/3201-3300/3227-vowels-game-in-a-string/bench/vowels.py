# LeetCode #3227 -- Alice wins exactly when there is a vowel. With none
# she cannot move. With an odd count she takes the whole string; with an
# even count she takes all but the last vowel, and whatever Bob then
# takes leaves a vowel for her to take with everything else. O(n)


def does_alice_win(s):
    return any(c in "aeiou" for c in s)


def next_random(seed):
    seed[0] = (seed[0] * 1103515245 + 12345) % 2147483648
    return seed[0] // 65536


def main():
    consonants = "bcdfghklmnprstxyz"
    vowels = "aeiou"
    seed = [3227]
    strings = []
    for _ in range(20):
        if next_random(seed) % 2 == 0:
            a = next_random(seed)
            at = (a * 32768 + next_random(seed)) % 100000
        else:
            at = -1
        s = []
        for i in range(100000):
            if i == at:
                s.append(vowels[next_random(seed) % 5])
            else:
                s.append(consonants[next_random(seed) % 17])
        strings.append("".join(s))
    wins = 0
    check = 0
    for _ in range(100):
        for i, s in enumerate(strings):
            won = does_alice_win(s)
            if won:
                wins += 1
            check = (check * 31 + (i + 1 if won else 0)) % 1000000007
    print(f"20 strings of 100000 letters, 100 rounds: Alice wins {wins}, checksum {check}")


main()
