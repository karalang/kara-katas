# LeetCode #2928: Distribute Candies Among Children I -- the bench's
# Python mirror (candies.kara here): the ★ arm, two loops over the first
# two shares, over every case LeetCode allows.


def distribute_candies(n, limit):
    ways = 0
    for a in range(min(n, limit) + 1):
        for b in range(min(n - a, limit) + 1):
            if n - a - b <= limit:
                ways += 1
    return ways


def main():
    rounds = 300
    check = 0
    for rnd in range(rounds):
        for n in range(1, 51):
            for limit in range(1, 51):
                check = (check * 31 + distribute_candies(n, limit) + rnd) % 1000000007
    print(f"2500 cases, {rounds} rounds: checksum {check}")


main()
