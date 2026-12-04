# LeetCode #3387 -- mirrors amount.kara: each day's pairs a graph both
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


# ---- the harness: the same in every arm --------------------------------

def next_random(seed):
    seed[0] = (seed[0] * 1103515245 + 12345) % 2147483648
    return seed[0] // 65536


NAMES = ["EUR", "USD", "JPY", "GBP", "CHF", "NGN", "INR", "CAD", "AUD", "SEK", "NOK", "MXN"]


def forest(seed, pool, n):
    names = NAMES[:pool]
    for i in range(pool - 1, 0, -1):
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
        rates.append([1.0, 2.0, 4.0, 8.0][next_random(seed) % 4])
    return pairs, rates


def ask(seed, pool, n1, n2):
    pairs1, rates1 = forest(seed, pool, n1)
    pairs2, rates2 = forest(seed, pool, n2)
    return max_amount("EUR", pairs1, rates1, pairs2, rates2)


def show(amounts):
    return "[" + ", ".join(f"{a:.5f}" for a in amounts) + "]"


def main():
    examples = [
        max_amount("EUR", [["EUR", "USD"], ["USD", "JPY"]], [2.0, 3.0], [["JPY", "USD"], ["USD", "CHF"], ["CHF", "EUR"]], [4.0, 5.0, 6.0]),
        max_amount("NGN", [["NGN", "EUR"]], [9.0], [["NGN", "EUR"]], [6.0]),
        max_amount("USD", [["USD", "EUR"]], [1.0], [["EUR", "JPY"]], [10.0]),
        max_amount("GBP", [["USD", "EUR"]], [2.0], [["EUR", "USD"]], [3.0]),
        max_amount("A", [["A", "B"], ["A", "C"]], [2.0, 5.0], [["B", "A"], ["C", "A"]], [3.0, 1.5]),
        max_amount("X", [["X", "Y"], ["Y", "Z"]], [4.0, 2.5], [["X", "Y"], ["Y", "Z"]], [4.0, 2.5]),
    ]
    print(show(examples))
    seed = [3387]
    big = [ask(seed, 12, 10, 10), ask(seed, 12, 10, 10), ask(seed, 11, 10, 10)]
    print(show(big))
    total = 0
    check = 0
    for _ in range(2000):
        pool = 2 + next_random(seed) % 5
        n1 = 1 + next_random(seed) % (pool - 1)
        n2 = 1 + next_random(seed) % (pool - 1)
        got = math.floor(ask(seed, pool, n1, n2) * 1000.0 + 0.5)
        total += got
        check = (check * 31 + got) % 1000000007
    print(f"2000 random days: sum {total}, checksum {check}")


main()
