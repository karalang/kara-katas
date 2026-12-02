# LeetCode #3100 bench -- the ★ arm's mirror: only the empties matter;
# while they reach the rate, trade for a full bottle, drink it and raise
# the rate.


def max_bottles_drunk(num_bottles, num_exchange):
    drunk = num_bottles
    empty = num_bottles
    rate = num_exchange
    while empty >= rate:
        empty -= rate
        rate += 1
        drunk += 1
        empty += 1
    return drunk


def main():
    count = 64000
    total = 0
    check = 0
    for x in range(1, count + 1):
        drunk = max_bottles_drunk(25 * x, 1 + x % 100)
        total += drunk
        check = (check * 31 + drunk) % 1000000007
    print(f"{count} pairs up to {25 * count} bottles: drunk {total}, checksum {check}")


main()
