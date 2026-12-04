# LeetCode #1475: Final Prices With a Special Discount in a Shop --
# bench, Python mirror of final_prices.kara


def final_prices(prices):
    paid = list(prices)
    waiting = []
    for j, p in enumerate(prices):
        while waiting:
            i = waiting[-1]
            if prices[i] < p:
                break
            paid[i] -= p
            waiting.pop()
        waiting.append(j)
    return paid


seed = 1475


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


def main():
    shops = [[1 + next_random() % 1000 for _ in range(500)] for _ in range(1000)]
    check = 0
    for pass_ in range(40):
        for s in range(1000):
            shops[s][check % 500] = 1 + (check // 7) % 1000
            paid = final_prices(shops[s])
            total = 0
            for j, x in enumerate(paid):
                total += x * (j + 1)
            check = (check * 31 + total + pass_) % 1000000007
    print(f"40 passes over 1000 shops of 500 prices: checksum {check}")


main()
