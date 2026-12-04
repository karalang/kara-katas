# LeetCode #3332 -- the bench, in Python, the same as tourist.kara: day by day, the best score that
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
    # 10 tours of 200 cities and 200 days, the constraints' most, scores
    # from 1 to a top of 1 to 100, all drawn before any is answered
    seed = [3332]
    cases = []
    for _ in range(10):
        top = 1 + next_random(seed) % 100
        cases.append(random_scores(seed, 200, 200, top))
    total = 0
    check = 0
    for stay, travel in cases:
        score = max_score(200, 200, stay, travel)
        total += score
        check = (check * 31 + score) % 1000000007
    print(f"{len(cases)} tours of 200 cities and 200 days: sum {total}, checksum {check}")


main()
