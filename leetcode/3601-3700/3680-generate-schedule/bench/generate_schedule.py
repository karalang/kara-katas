#!/usr/bin/env python3
# Bench for LeetCode #3680: the star arm
# generating the n = 50 schedule -- the size
# ceiling, 2450 matches -- 400 times. Each
# case runs the full star arm, the
# circle-method rounds with the
# disjoint-first boundary rule and the home
# and away legs, then validates the schedule
# (all ordered pairs once, no team on
# consecutive days) and checksums it match by
# match as c = (c * 131 + home * 64 + away) %
# 1000000007. The sink folds each case's
# validity * 10000 + length and then its
# schedule checksum, check = (check * 131 +
# code) % 1000000007, and prints "400 cases:
# checksum N". Generation, validation and
# checksumming are inside the timed region
# for every implementation, and every mirror
# replicates the star arm exactly, so the
# schedule checksum pins the schedule itself,
# not just its validity.
#


MOD = 1000000007


def generate_schedule(n):
    if n <= 4:
        return []
    big_n = n if n % 2 == 0 else n + 1
    rounds = []
    for r in range(big_n - 1):
        round_ = []
        if r < n and big_n - 1 < n:
            round_.append([r, big_n - 1])
        for k in range(1, big_n // 2):
            a = (r + k) % (big_n - 1)
            b = (r - k) % (big_n - 1)
            if a < n and b < n:
                round_.append([a, b])
        rounds.append(round_)
    schedule = []
    for leg in range(2):
        if n == 5 and leg == 0:
            order = [0, 2, 1, 3, 4]
        elif n == 5:
            order = [1, 0, 3, 2, 4]
        else:
            order = range(len(rounds))
        for ri in order:
            matches = [[a, b] if leg == 0
                       else [b, a]
                       for a, b in rounds[ri]]
            start = 0
            if schedule:
                p, q = schedule[-1]
                while (matches[start][0] in (p, q)
                       or matches[start][1]
                       in (p, q)):
                    start += 1
            schedule.append(matches[start])
            for offset, match in enumerate(matches):
                if offset != start:
                    schedule.append(match)
    return schedule


def valid_schedule(n, schedule):
    if n <= 4:
        return 1 if len(schedule) == 0 else 0
    if len(schedule) != n * (n - 1):
        return 0
    seen = bytearray(n * n)
    for i, match in enumerate(schedule):
        if len(match) != 2:
            return 0
        a, b = match
        if (a < 0 or a >= n or b < 0 or b >= n
                or a == b or seen[a * n + b]):
            return 0
        seen[a * n + b] = 1
        if i > 0:
            p, q = schedule[i - 1]
            if a in (p, q) or b in (p, q):
                return 0
    return 1


def schedule_checksum(schedule):
    c = 0
    for a, b in schedule:
        c = (c * 131 + a * 64 + b) % MOD
    return c


def main():
    check = 0
    for _ in range(400):
        schedule = generate_schedule(50)
        code = (valid_schedule(50, schedule)
                * 10000 + len(schedule))
        check = (check * 131 + code) % MOD
        check = (check * 131
                 + schedule_checksum(schedule)) % MOD
    print(f"400 cases: checksum {check}")


if __name__ == "__main__":
    main()
