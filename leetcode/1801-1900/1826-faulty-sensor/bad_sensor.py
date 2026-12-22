#!/usr/bin/env python3
# LeetCode #1826: Faulty Sensor -- Python mirror of the ★ arm: first
# difference, then both shifted-tail hypotheses.

def bad_sensor(sensor1, sensor2):
    n = len(sensor1)
    i = 0
    while i < n and sensor1[i] == sensor2[i]:
        i += 1
    if i == n:
        return -1
    hyp1 = all(sensor1[k] == sensor2[k + 1] for k in range(i, n - 1))
    hyp2 = all(sensor2[k] == sensor1[k + 1] for k in range(i, n - 1))
    if hyp1 and not hyp2:
        return 1
    if hyp2 and not hyp1:
        return 2
    return -1


def next_random(seed):
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed, seed // 65536


def make_case(n, hi, seed):
    truth = []
    for _ in range(n + 1):
        seed, r = next_random(seed)
        truth.append(r % (hi + 1))
    seed, r = next_random(seed)
    faulty = 1 + r % 2
    seed, r = next_random(seed)
    drop = r % (n + 1)
    other = truth[:n]
    faulty_arr = [truth[j] for j in range(n + 1) if j != drop][:n]
    if faulty == 1:
        return faulty_arr, other, seed
    return other, faulty_arr, seed


def main():
    shown = [
        bad_sensor([2, 3, 4, 5], [2, 1, 3, 4]),
        bad_sensor([2, 2, 2, 2, 2], [2, 2, 2, 2, 5]),
        bad_sensor([2, 3, 2, 2, 3, 2], [2, 3, 2, 3, 2, 7]),
        bad_sensor([1, 2, 3], [1, 2, 3]),
        bad_sensor([5], [9]),
        bad_sensor([1, 2], [1, 3]),
    ]
    print(" ".join(map(str, shown)))
    seed = 1826
    big1, big2, seed = make_case(100000, 3, seed)
    print(f"100000-length sensors: {bad_sensor(big1, big2)}")
    check = 0
    total = 0
    for _ in range(2000):
        seed, r = next_random(seed)
        n = 1 + r % 40
        s1, s2, seed = make_case(n, 3, seed)
        got = bad_sensor(s1, s2)
        total += got
        check = (check * 131 + got + 2) % 1000000007
    print(f"2000 random cases: {total} in all, checksum {check}")


if __name__ == "__main__":
    main()
