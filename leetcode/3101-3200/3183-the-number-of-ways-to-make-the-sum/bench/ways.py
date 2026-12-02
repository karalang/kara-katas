# Mirror of ways.kara's bench (the ★ arm).

MOD = 1000000007


def next_random(state):
    state[0] = (state[0] * 1103515245 + 12345) % 2147483648
    return state[0] // 65536


def number_of_ways(n):
    ways = [0] * (n + 1)
    ways[0] = 1
    for coin in [1, 2, 6]:
        for s in range(coin, n + 1):
            ways[s] = (ways[s] + ways[s - coin]) % MOD
    answer = ways[n]
    for fours in range(1, 3):
        if n >= 4 * fours:
            answer = (answer + ways[n - 4 * fours]) % MOD
    return answer


def main():
    seed = [3183]
    sums = [90000 + next_random(seed) % 10001 for _ in range(240)]
    total = 0
    check = 0
    for n in sums:
        ways = number_of_ways(n)
        total = (total + ways) % MOD
        check = (check * 31 + ways) % MOD
    print(f"240 sums from 90000 to 100000: ways sum {total}, checksum {check}")


main()
