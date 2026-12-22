#!/usr/bin/env python3
# LeetCode #1826 bench -- Python: the star arm (first difference,
# both hypotheses) on 200 rounds of 100000 values from 0 to 100,
# drawn from the LCG, the dropped value at position 99990 and the
# faulty sensor alternating each round.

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


def main():
    seed = 1826
    check = 0
    for round_ in range(200):
        truth = []
        for _ in range(100001):
            seed = (seed * 1103515245 + 12345) % 2147483648
            truth.append((seed // 65536) % 101)
        faulty_arr = [truth[k] if k < 99990 else truth[k + 1] for k in range(100000)]
        other = truth[:100000]
        if round_ % 2 == 0:
            s1, s2 = faulty_arr, other
        else:
            s1, s2 = other, faulty_arr
        check = (check * 131 + bad_sensor(s1, s2) + 2) % 1000000007
    print(f"200 rounds of 100000 numbers: checksum {check}")


if __name__ == "__main__":
    main()
