# LeetCode #2591: Distribute Money to Maximum Children -- Python mirror of
# the ★ arm (money.kara): every child takes 1, then 7 more raises one to
# 8, and the two bad leftovers each cost one child at 8.


def dist_money(money, children):
    if money < children:
        return -1
    rest = money - children
    eights = min(rest // 7, children)
    left = rest - 7 * eights
    if eights == children and left > 0:
        return eights - 1
    if eights == children - 1 and left == 3:
        return eights - 1
    return eights


# ---- test harness ---------------------------------------------------------

def main():
    fixed = [(20, 3), (16, 2), (1, 2), (12, 2), (17, 2), (200, 30), (28, 4), (5, 5)]
    for money, children in fixed:
        print(f"money {money}, children {children} -> {dist_money(money, children)}")
    total = 0
    check = 0
    for money in range(1, 201):
        for children in range(2, 31):
            answer = dist_money(money, children)
            total += answer
            check = (check * 31 + answer + 1) % 1000000007
    print(f"5800 cases: total {total}, checksum {check}")


main()
