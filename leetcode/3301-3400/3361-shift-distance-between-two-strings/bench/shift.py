# LeetCode #3361 -- the bench in Python, the ★ arm: prefix sums of the costs over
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


# ---- the bench ----------------------------------------------------------

def next_random(seed):
    seed[0] = (seed[0] * 1103515245 + 12345) % 2147483648
    return seed[0] // 65536


def main():
    # two strings of 10^5 random letters, the constraints' most, and two
    # rows of costs to 10^9, drawn once; then 240 rounds, the r-th with
    # the costs moved r letters on
    seed = [3361]
    n = 100000
    s = "".join(chr(97 + next_random(seed) % 26) for _ in range(n))
    t = "".join(chr(97 + next_random(seed) % 26) for _ in range(n))
    next_cost = [(next_random(seed) * 32768 + next_random(seed)) % 1000000001 for _ in range(26)]
    previous_cost = [(next_random(seed) * 32768 + next_random(seed)) % 1000000001 for _ in range(26)]
    total = 0
    check = 0
    for r in range(240):
        nexts = [next_cost[(j + r) % 26] for j in range(26)]
        previous = [previous_cost[(j + r) % 26] for j in range(26)]
        got = shift_distance(s, t, nexts, previous)
        total += got
        check = (check * 31 + got) % 1000000007
    print(f"240 rounds over 100000 letters: sum {total}, checksum {check}")


main()
