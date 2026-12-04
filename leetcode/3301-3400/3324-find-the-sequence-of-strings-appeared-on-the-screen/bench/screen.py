# LeetCode #3324 -- the bench, in Python, the same as screen.kara: one buffer of bytes; for each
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


def main():
    # 3200 targets of 400 letters, the constraints' most, drawn at random,
    # all before any is answered; each string folded by its length and
    # last letter
    seed = [3324]
    targets = [random_target(seed, 400, 26) for _ in range(3200)]
    total = 0
    check = 0
    for target in targets:
        for s in string_sequence(target):
            total += 1
            check = (check * 31 + len(s) * 26 + ord(s[-1])) % 1000000007
    print(f"{len(targets)} targets of 400 letters: {total} strings, checksum {check}")


main()
