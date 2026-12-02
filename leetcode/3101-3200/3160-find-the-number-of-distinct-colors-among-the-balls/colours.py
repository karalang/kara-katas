# LeetCode #3160 -- mirror of the ★ arm (a_colours.kara): each ball's
# colour and each colour's count of balls, a colour dropped when its
# count reaches 0, the distinct colours the second map's length.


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


def summary(answer, check):
    c = check
    for a in answer:
        c = (c * 31 + a) % 1000000007
    return sum(answer), c


def fmt(v):
    return "[" + ", ".join(str(a) for a in v) + "]"


def main():
    print(f"{fmt(query_results(4, [[1, 4], [2, 5], [1, 3], [3, 4]]))} {fmt(query_results(4, [[0, 1], [1, 2], [2, 2], [3, 4], [4, 5]]))}")
    seed = [3160]
    line = []
    for balls, colours in [(1000000001, 1000000000), (1000000001, 10), (10, 1000000000), (100, 100)]:
        queries = queries_for(100000, balls, colours, seed)
        total, check = summary(query_results(balls - 1, queries), 0)
        line.append(f"{total} ({check})")
    print(" ".join(line))
    total = 0
    check = 0
    for _ in range(3000):
        q = 1 + next_random(seed) % 10
        balls = 1 + next_random(seed) % 5
        colours = 1 + next_random(seed) % 5
        t, check = summary(query_results(balls - 1, queries_for(q, balls, colours, seed)), check)
        total += t
    print(f"3000 random runs: {total} in all, checksum {check}")


main()
