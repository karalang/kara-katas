# LeetCode #3324 -- the ★ arm in Python: one buffer of bytes; for each
# letter of the target, key 1 puts an `a` on the end, and key 2 moves the
# last letter on until it is the target's; the screen copied out after
# every press.


def string_sequence(target):
    screen = bytearray()
    seen = []
    for c in target.encode():
        screen.append(ord("a"))
        seen.append(screen.decode())
        while screen[-1] != c:
            screen[-1] += 1
            seen.append(screen.decode())
    return seen


def next_random(seed):
    seed[0] = (seed[0] * 1103515245 + 12345) % 2147483648
    return seed[0] // 65536


def random_target(seed, n, top):
    letters = "abcdefghijklmnopqrstuvwxyz"
    return "".join(letters[next_random(seed) % top] for _ in range(n))


def fold(seen):
    letters = 0
    check = 0
    for s in seen:
        for b in s.encode():
            check = (check * 131 + b) % 1000000007
        check = (check * 131 + 1) % 1000000007
        letters += len(s)
    return f"{len(seen)} strings, {letters} letters, checksum {check}"


def main():
    for target in ["abc", "he", "a", "bz"]:
        print("[" + ", ".join(string_sequence(target)) + "]")
    seed = [3324]
    big = ["z" * 400, "a" * 400, random_target(seed, 400, 26)]
    for target in big:
        print(fold(string_sequence(target)))
    check = 0
    total = 0
    for _ in range(2000):
        n = 1 + next_random(seed) % 30
        top = 1 + next_random(seed) % 26
        seen = string_sequence(random_target(seed, n, top))
        total += len(seen)
        for s in seen:
            for b in s.encode():
                check = (check * 131 + b) % 1000000007
            check = (check * 131 + 1) % 1000000007
    print(f"2000 random targets: {total} strings, checksum {check}")


main()
