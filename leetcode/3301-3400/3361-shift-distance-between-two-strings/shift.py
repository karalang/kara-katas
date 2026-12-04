# LeetCode #3361 -- the ★ arm in Python: prefix sums of the costs over
# the alphabet laid out twice, so a shift forward from a to b is the
# sum of nextCost over a up to b - 1 and a shift backward the sum of
# previousCost over b + 1 up to a, both read in O(1); each letter takes
# the cheaper way round.


def shift_distance(s, t, next_cost, previous_cost):
    forward = [0] * 53
    backward = [0] * 53
    for i in range(52):
        forward[i + 1] = forward[i] + next_cost[i % 26]
        backward[i + 1] = backward[i] + previous_cost[i % 26]
    total = 0
    for a, b in zip(s.encode(), t.encode()):
        x = a - 97
        y = b - 97
        up = forward[y + 26 if y < x else y] - forward[x]
        down = backward[x + 26 + 1 if x < y else x + 1] - backward[y + 1]
        total += min(up, down)
    return total


# ---- the harness: the same in every arm --------------------------------

def next_random(seed):
    seed[0] = (seed[0] * 1103515245 + 12345) % 2147483648
    return seed[0] // 65536


def random_word(seed, length, letters):
    return "".join(chr(97 + next_random(seed) % letters) for _ in range(length))


def main():
    # LeetCode's two examples and three more: a string to itself, z to a
    # the short way, and a to z with the short way dear
    ones = [1] * 26
    zero_but_a = [100] + [0] * 25
    prev_example = [1, 100] + [0] * 24
    dear = [1] * 25 + [5000]
    examples = [
        ("abab", "baba", zero_but_a, prev_example),
        ("leet", "code", ones, ones),
        ("kara", "kara", ones, ones),
        ("z", "a", ones, ones),
        ("a", "z", ones, dear[::-1]),
    ]
    print(f"[{', '.join(str(shift_distance(*e)) for e in examples)}]")
    # 10^5 letters, the constraints' most, with costs to 10^9: a's to
    # z's, random letters, and random letters to the same letters
    seed = [3361]
    n = 100000
    high_next = [(next_random(seed) * 32768 + next_random(seed)) % 1000000001 for _ in range(26)]
    high_prev = [(next_random(seed) * 32768 + next_random(seed)) % 1000000001 for _ in range(26)]
    s = random_word(seed, n, 26)
    t = random_word(seed, n, 26)
    big = [
        shift_distance("a" * n, "z" * n, high_next, high_prev),
        shift_distance(s, t, high_next, high_prev),
        shift_distance(s, s, high_next, high_prev),
    ]
    print(f"[{', '.join(str(b) for b in big)}]")
    # 2000 random pairs of 1 to 30 letters from the first 1 to 26, costs
    # from 0 to a top of 0 to 20
    total = 0
    check = 0
    for _ in range(2000):
        length = 1 + next_random(seed) % 30
        letters = 1 + next_random(seed) % 26
        top = next_random(seed) % 21
        next_cost = [next_random(seed) % (top + 1) for _ in range(26)]
        previous_cost = [next_random(seed) % (top + 1) for _ in range(26)]
        s = random_word(seed, length, letters)
        t = random_word(seed, length, letters)
        got = shift_distance(s, t, next_cost, previous_cost)
        total += got
        check = (check * 31 + got) % 1000000007
    print(f"2000 random pairs: sum {total}, checksum {check}")


main()
