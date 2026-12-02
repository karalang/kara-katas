# Mirror of ways.kara (the ★ arm) and its harness.

MOD = 1000000007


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
    examples = [4, 12, 5, 1, 8, 100000, 99999]
    answers = [number_of_ways(n) for n in examples]
    print("[" + ", ".join(str(a) for a in answers) + "]")
    total = 0
    check = 0
    for n in range(1, 3001):
        ways = number_of_ways(n)
        total = (total + ways) % 1000000007
        check = (check * 31 + ways) % 1000000007
    print(f"n from 1 to 3000: ways sum {total}, checksum {check}")


main()
