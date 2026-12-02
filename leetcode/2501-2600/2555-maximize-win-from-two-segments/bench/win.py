# LeetCode #2555 bench, Python: the ★ arm (a sliding window plus the best
# window ending before it) over 40 cases of 10^5 prizes, 10 passes.


def maximize_win(prizes, k):
    n = len(prizes)
    best = [0] * (n + 1)
    answer = 0
    left = 0
    for right in range(n):
        while prizes[right] - prizes[left] > k:
            left += 1
        window = right - left + 1
        answer = max(answer, window + best[left])
        best[right + 1] = max(best[right], window)
    return answer


seed = 2555


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


def wide_random():
    a = next_random()
    return a * 32768 + next_random()


cases = [sorted(wide_random() % 1000000000 + 1 for _ in range(100000)) for _ in range(40)]
n = len(cases)
check = 0
for p in range(10):
    start = check % n
    k = 5000 + p * 20000
    for i in range(n):
        a = maximize_win(cases[(start + i) % n], k)
        check = (check * 31 + a + p) % 1000000007
print(f"10 passes over 40 cases of 100000 prizes: checksum {check}")
