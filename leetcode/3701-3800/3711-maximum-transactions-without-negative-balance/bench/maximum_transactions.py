# Bench for LeetCode #3711: the star arm
# on 200 cases generated in the loop, each
# 5000 transactions uniform in -1000..1000
# from the LCG seeded 3711 (state =
# (state * 1103515245 + 12345) %
# 2147483648, draw = state / 65536),
# continuing across cases. Each case runs
# the regret greedy with a min-heap of
# taken transactions; generation is inside
# the timed region for every
# implementation. The sink folds each
# answer with fold(check, ans) =
# (check * 131 + ans) % 1000000007 and
# prints "200 cases: checksum N".

import heapq



def max_transactions(transactions):
    balance = 0
    taken = []
    count = 0
    for x in transactions:
        balance += x
        heapq.heappush(taken, x)
        count += 1
        if balance < 0:
            balance -= heapq.heappop(taken)
            count -= 1
    return count


def main():
    seed = 3711
    check = 0
    for _ in range(200):
        transactions = []
        for _ in range(5000):
            seed = (seed * 1103515245 + 12345) % 2147483648
            transactions.append(seed // 65536 % 2001 - 1000)
        check = (check * 131
                 + max_transactions(transactions)) % 1000000007
    print(f"200 cases: checksum {check}")


if __name__ == "__main__":
    main()
