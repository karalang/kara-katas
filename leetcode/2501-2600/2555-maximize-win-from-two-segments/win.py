# LeetCode #2555: Maximize Win From Two Segments -- Python mirror of the ★
# arm (win.kara): a sliding window, plus the best window that ends before
# its left end.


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


fixed = [
    ([1, 1, 2, 2, 3, 3, 5], 2),
    ([1, 2, 3, 4], 0),
    ([7], 0),
    ([1, 1, 1, 1], 0),
    ([1, 10, 20, 30, 40], 9),
    ([1, 2, 3, 100, 101, 102, 200], 2),
    ([1, 1000000000], 1000000000),
]
for prizes, k in fixed:
    print(f"[{', '.join(map(str, prizes))}], k = {k} -> {maximize_win(prizes, k)}")
for count, most, top, span in [(2000, 10, 30, 11), (20, 60, 1000000000, 100000000)]:
    total = 0
    check = 0
    for _ in range(count):
        n = next_random() % most + 1
        k = wide_random() % span
        prizes = sorted(wide_random() % top + 1 for _ in range(n))
        answer = maximize_win(prizes, k)
        total += answer
        check = (check * 31 + answer) % 1000000007
    print(f"{count} cases of up to {most} prizes: total {total}, checksum {check}")
