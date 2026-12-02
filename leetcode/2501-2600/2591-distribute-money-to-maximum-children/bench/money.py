# LeetCode #2591: Distribute Money to Maximum Children -- the ★ arm in
# Python, benched: the same closed form and the same workload as
# money.kara.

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


def main():
    check = 0
    for sweep in range(10000):
        for money in range(1, 201):
            for children in range(2, 31):
                check = (check * 31 + dist_money(money, children) + 1 + sweep) % 1000000007
    print(f"10000 sweeps over 5800 cases: checksum {check}")


main()
