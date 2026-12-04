# LeetCode #3325 -- the bench, in Python, the same as kfreq.kara: one sliding window; for each end,
# the start moves on while the end's letter occurs k times in the window,
# and every start before it is counted.


def number_of_substrings(s, k):
    b = s.encode()
    count = [0] * 26
    left = 0
    total = 0
    for c in b:
        count[c - 97] += 1
        while count[c - 97] >= k:
            count[b[left] - 97] -= 1
            left += 1
        total += left
    return total


def next_random(seed):
    seed[0] = (seed[0] * 1103515245 + 12345) % 2147483648
    return seed[0] // 65536


def random_word(seed, n, top):
    letters = "abcdefghijklmnopqrstuvwxyz"
    return "".join(letters[next_random(seed) % top] for _ in range(n))


def main():
    # 640 words of 3000 letters, the constraints' most, each from the
    # first 1 to 26 letters, each asked for 20 values of k from 1 to 100,
    # all drawn before any is answered
    seed = [3325]
    cases = []
    for _ in range(640):
        top = 1 + next_random(seed) % 26
        s = random_word(seed, 3000, top)
        ks = [1 + next_random(seed) % 100 for _ in range(20)]
        cases.append((s, ks))
    total = 0
    check = 0
    for s, ks in cases:
        for k in ks:
            count = number_of_substrings(s, k)
            total += count
            check = (check * 31 + count) % 1000000007
    print(f"{len(cases)} words of 3000 letters, 20 questions each: sum {total}, checksum {check}")


main()
