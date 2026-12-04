# LeetCode #3387 -- mirrors bench/amount.kara: each day's pairs a graph both
# ways, a breadth-first walk from the starting currency finding how much
# of each currency one unit buys; the answer the most any currency
# carries over, first[c] / second[c], and 1 with no conversion at all.
import math
from collections import deque


def reach(start, pairs, rates):
    near = {}
    for pair, rate in zip(pairs, rates):
        near.setdefault(pair[0], []).append((pair[1], rate))
        near.setdefault(pair[1], []).append((pair[0], 1.0 / rate))
    amount = {start: 1.0}
    queue = deque([start])
    while queue:
        at = queue.popleft()
        here = amount[at]
        for to, rate in near.get(at, []):
            if to not in amount:
                amount[to] = here * rate
                queue.append(to)
    return amount


def max_amount(initial_currency, pairs1, rates1, pairs2, rates2):
    first = reach(initial_currency, pairs1, rates1)
    second = reach(initial_currency, pairs2, rates2)
    best = 1.0
    for currency, bought in first.items():
        back = second.get(currency)
        if back is not None:
            best = max(best, bought / back)
    return best



# ---- the bench --------------------------------------------------------

def next_random(seed):
    seed[0] = (seed[0] * 1103515245 + 12345) % 2147483648
    return seed[0] // 65536


NAMES = ["EUR", "USD", "JPY", "GBP", "CHF", "NGN", "INR", "CAD", "AUD", "SEK", "NOK", "MXN"]


def forest(seed, n):
    names = NAMES[:]
    for i in range(11, 0, -1):
        j = next_random(seed) % (i + 1)
        names[i], names[j] = names[j], names[i]
    pairs = []
    rates = []
    for k in range(n):
        child = names[k + 1]
        parent = names[next_random(seed) % (k + 1)]
        if next_random(seed) % 2 == 0:
            pairs.append([parent, child])
        else:
            pairs.append([child, parent])
        rates.append(1.0 + (next_random(seed) % 5) * 0.25)
    return pairs, rates


def main():
    # 100 pairs of days of 10 pairs each, the constraints' most, over 12
    # currencies, rates from 1.0 to 2.0 in steps of 0.25, drawn once; then
    # 450000 rounds, the r-th setting one first-day rate anew and asking
    # again
    seed = [3387]
    days = []
    for _ in range(100):
        pairs1, rates1 = forest(seed, 10)
        pairs2, rates2 = forest(seed, 10)
        days.append([pairs1, rates1, pairs2, rates2])
    total = 0
    check = 0
    for r in range(450000):
        d = days[r % 100]
        d[1][r * 7 % 10] = 1.0 + (next_random(seed) % 5) * 0.25
        got = math.floor(max_amount("EUR", d[0], d[1], d[2], d[3]) * 1000.0 + 0.5)
        total += got
        check = (check * 31 + got) % 1000000007
    print(f"450000 rounds over 100 pairs of days: sum {total}, checksum {check}")


main()
