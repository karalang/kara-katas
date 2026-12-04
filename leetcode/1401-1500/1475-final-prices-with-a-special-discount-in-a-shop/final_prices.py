# LeetCode #1475: Final Prices With a Special Discount in a Shop --
# Python mirror of final_prices.kara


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


seed = 0


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


def draw(n, top):
    return [1 + next_random() % top for _ in range(n)]


def show(v):
    return "[" + ",".join(str(x) for x in v) + "]"


def main():
    global seed
    print(show(final_prices([8, 4, 6, 2, 3])))
    print(show(final_prices([1, 2, 3, 4, 5])))
    print(show(final_prices([10, 1, 1, 6])))
    print(show(final_prices([7])))
    print(show(final_prices([5] * 4)))
    print(show(final_prices([3, 9, 27, 81])))
    print(show(final_prices([81, 27, 9, 3])))
    seed = 1475
    most = final_prices(draw(500, 1000))
    print(f"500 prices: paid {sum(most)}")
    check = 0
    for _ in range(3000):
        n = 1 + next_random() % 60
        top = 1 + next_random() % 1000
        for x in final_prices(draw(n, top)):
            check = (check * 31 + x) % 1000000007
    print(f"3000 random shops: checksum {check}")


main()
