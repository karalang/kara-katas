# LeetCode #3160 -- the ★ arm in Python: each ball's colour and each
# colour's count of balls, a colour dropped when its count reaches 0,
# the distinct colours the second map's length.


def query_results(limit, queries):
    colour_of = {}
    balls_of = {}
    answer = []
    for ball, colour in queries:
        if ball in colour_of:
            old = colour_of[ball]
            left = balls_of[old] - 1
            if left == 0:
                del balls_of[old]
            else:
                balls_of[old] = left
        colour_of[ball] = colour
        balls_of[colour] = balls_of.get(colour, 0) + 1
        answer.append(len(balls_of))
    return answer


def next_random(seed):
    seed[0] = (seed[0] * 1103515245 + 12345) % 2147483648
    return seed[0] // 65536


def draw(top, seed):
    a = next_random(seed)
    b = next_random(seed)
    return (a * 32768 + b) % top


def queries_for(q, balls, colours, seed):
    out = []
    for _ in range(q):
        b = draw(balls, seed)
        c = 1 + draw(colours, seed)
        out.append([b, c])
    return out


def main():
    seed = [3160]
    cases = []
    for balls, colours in [(1000000001, 1000000000), (1000000001, 10), (10, 1000000000), (100, 100)]:
        cases.append((balls - 1, queries_for(100000, balls, colours, seed)))
    total = 0
    check = 0
    for _ in range(30):
        for limit, queries in cases:
            for a in query_results(limit, queries):
                total += a
                check = (check * 31 + a) % 1000000007
    print(f"4 runs of 100000 queries, 30 rounds: {total} in all, checksum {check}")


main()
