# LeetCode #2928: Distribute Candies Among Children I -- the Python
# mirror of the ★ arm (candies.kara): the first two children's shares
# tried in two loops, the third taking the rest.


def distribute_candies(n, limit):
    ways = 0
    for a in range(min(n, limit) + 1):
        for b in range(min(n - a, limit) + 1):
            if n - a - b <= limit:
                ways += 1
    return ways


def main():
    print(f"{distribute_candies(5, 2)} {distribute_candies(3, 3)}")
    print(f"{distribute_candies(50, 50)} {distribute_candies(50, 1)} {distribute_candies(50, 17)}")
    zero = 0
    check = 0
    for n in range(1, 51):
        for limit in range(1, 51):
            ways = distribute_candies(n, limit)
            if ways == 0:
                zero += 1
            check = (check * 31 + ways) % 1000000007
    print(f"2500 cases: {zero} with no way, checksum {check}")


main()
