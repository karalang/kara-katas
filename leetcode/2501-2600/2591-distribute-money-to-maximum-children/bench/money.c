// LeetCode #2591: Distribute Money to Maximum Children -- the ★ arm in C,
// benched: the same closed form and the same workload as money.kara.

#include <stdint.h>
#include <stdio.h>

static int64_t dist_money(int64_t money, int64_t children) {
    if (money < children) return -1;
    int64_t rest = money - children;
    int64_t eights = rest / 7 < children ? rest / 7 : children;
    int64_t left = rest - 7 * eights;
    if (eights == children && left > 0) return eights - 1;
    if (eights == children - 1 && left == 3) return eights - 1;
    return eights;
}

int main(void) {
    int64_t check = 0;
    for (int64_t sweep = 0; sweep < 10000; sweep++)
        for (int64_t money = 1; money <= 200; money++)
            for (int64_t children = 2; children <= 30; children++)
                check = (check * 31 + dist_money(money, children) + 1 + sweep) % 1000000007;
    printf("10000 sweeps over 5800 cases: checksum %lld\n", (long long)check);
    return 0;
}
