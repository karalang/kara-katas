# LeetCode #3227 -- Alice wins exactly when there is a vowel. With none
# she cannot move. With an odd count she takes the whole string; with an
# even count she takes all but the last vowel, and whatever Bob then
# takes leaves a vowel for her to take with everything else. O(n)


def does_alice_win(s):
    return any(c in "aeiou" for c in s)


def next_random(seed):
    seed[0] = (seed[0] * 1103515245 + 12345) % 2147483648
    return seed[0] // 65536


def letters(count, vowel_in, seed):
    vowels = "aeiou"
    consonants = "bcdfghklmnprstxyz"
    s = []
    for _ in range(count):
        if next_random(seed) % vowel_in == 0:
            s.append(vowels[next_random(seed) % 5])
        else:
            s.append(consonants[next_random(seed) % 17])
    return "".join(s)


def show(b):
    return "true" if b else "false"


def main():
    cases = ["leetcoder", "bcbbbcb", "a", "b", "rhythm", "zzzzzzzzzu"]
    print("[" + ", ".join(show(does_alice_win(s)) for s in cases) + "]")
    seed = [3227]
    plain = "bcd" * 33333 + "b"
    last = plain[:-1] + "o"
    sparse = letters(100000, 1000, seed)
    print(f"[{show(does_alice_win(plain))}, {show(does_alice_win(last))}, {show(does_alice_win(sparse))}]")
    wins = 0
    check = 0
    for _ in range(3000):
        count = 1 + next_random(seed) % 30
        vowel_in = 2 + next_random(seed) % 39
        s = letters(count, vowel_in, seed)
        won = does_alice_win(s)
        if won:
            wins += 1
        check = (check * 31 + (count if won else vowel_in)) % 1000000007
    print(f"3000 random strings: Alice wins {wins}, checksum {check}")


main()
