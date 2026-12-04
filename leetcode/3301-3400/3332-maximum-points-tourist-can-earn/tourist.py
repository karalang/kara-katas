# LeetCode #3332 -- the ★ arm in Python: day by day, the best score that
# ends the day in each city, from the best of the day before plus the
# stay there or the move there; the answer is the best city at the end.


def max_score(n, k, stay_score, travel_score):
    best = [0] * n
    for day in range(k):
        nxt = [0] * n
        for frm in range(n):
            for to in range(n):
                earned = stay_score[day][frm] if to == frm else travel_score[frm][to]
                nxt[to] = max(nxt[to], best[frm] + earned)
        best = nxt
    return max(best, default=0)


def next_random(seed):
    seed[0] = (seed[0] * 1103515245 + 12345) % 2147483648
    return seed[0] // 65536


def random_scores(seed, n, k, top):
    stay = [[1 + next_random(seed) % top for _ in range(n)] for _ in range(k)]
    travel = [[0 if i == j else 1 + next_random(seed) % top for j in range(n)] for i in range(n)]
    return stay, travel


def main():
    examples = [
        (2, 1, [[2, 3]], [[0, 2], [1, 0]]),
        (3, 2, [[3, 4, 2], [2, 1, 2]], [[0, 2, 1], [2, 0, 4], [3, 2, 0]]),
        (1, 3, [[5], [6], [7]], [[0]]),
        (2, 3, [[1, 1], [1, 1], [1, 1]], [[0, 9], [8, 0]]),
        (3, 1, [[4, 9, 2]], [[0, 10, 1], [3, 0, 3], [2, 2, 0]]),
    ]
    answers = [max_score(*e) for e in examples]
    print("[" + ", ".join(str(a) for a in answers) + "]")
    seed = [3332]
    stay, travel = random_scores(seed, 200, 200, 100)
    flat_stay = [[100] * 200 for _ in range(200)]
    flat_travel = [[0 if i == j else 1 for j in range(200)] for i in range(200)]
    print(f"[{max_score(200, 200, stay, travel)}, {max_score(200, 200, flat_stay, flat_travel)}]")
    total = 0
    check = 0
    for _ in range(2000):
        n = 1 + next_random(seed) % 12
        k = 1 + next_random(seed) % 12
        top = 1 + next_random(seed) % 100
        stay, travel = random_scores(seed, n, k, top)
        score = max_score(n, k, stay, travel)
        total += score
        check = (check * 31 + score) % 1000000007
    print(f"2000 random tours: sum {total}, checksum {check}")


main()
