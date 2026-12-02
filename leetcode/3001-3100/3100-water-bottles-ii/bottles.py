# LeetCode #3100 -- the ★ arm's mirror: only the empties matter; while
# they reach the rate, trade for a full bottle, drink it and raise the
# rate.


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


seed = 3100


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


def main():
    print(f"{max_bottles_drunk(13, 6)} {max_bottles_drunk(10, 3)}")
    grid_sum = 0
    grid_check = 0
    for bottles in range(1, 101):
        for exchange in range(1, 101):
            drunk = max_bottles_drunk(bottles, exchange)
            grid_sum += drunk
            grid_check = (grid_check * 31 + drunk) % 1000000007
    print(f"10000 pairs up to 100: drunk {grid_sum}, checksum {grid_check}")
    total = 0
    check = 0
    for _ in range(5000):
        high = next_random()
        low = next_random()
        bottles = 1 + (high * 32768 + low) % 10000
        exchange = 1 + next_random() % 100
        drunk = max_bottles_drunk(bottles, exchange)
        total += drunk
        check = (check * 31 + drunk) % 1000000007
    print(f"5000 random pairs: drunk {total}, checksum {check}")


main()
