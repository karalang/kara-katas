// LeetCode #1854: Maximum Population Year -- the bench in C: the ★ arm over
// 3 * 10^5 calls on 1000 lists of 100 people, built once, each born from
// 1950 to 2049 and dying one to 100 years after, up to 2050, each call's
// list drawn from the checksum so far. Each call is handed a pointer to the
// list, each person as their own two-number array, as LeetCode's C
// signature takes them, not a copy.
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>

static int64_t maximum_population(int64_t **logs, int64_t n) {
    int64_t change[101] = {0};
    for (int64_t i = 0; i < n; i++) {
        change[logs[i][0] - 1950] += 1;
        change[logs[i][1] - 1950] -= 1;
    }
    int64_t alive = 0, most = 0, year = 1950;
    for (int64_t i = 0; i < 101; i++) {
        alive += change[i];
        if (alive > most) {
            most = alive;
            year = 1950 + i;
        }
    }
    return year;
}

static int64_t seed = 1854;

static int64_t next_random(void) {
    seed = (seed * 1103515245 + 12345) % 2147483648LL;
    return seed / 65536;
}

static int64_t **lists[1000];

int main(void) {
    for (int l = 0; l < 1000; l++) {
        lists[l] = malloc(sizeof(int64_t *) * 100);
        for (int i = 0; i < 100; i++) {
            int64_t born = 1950 + next_random() % 100;
            int64_t died = born + 1 + next_random() % 100;
            lists[l][i] = malloc(2 * sizeof(int64_t));
            lists[l][i][0] = born;
            lists[l][i][1] = died < 2050 ? died : 2050;
        }
    }
    int64_t check = 0;
    for (int64_t call = 0; call < 300000; call++) {
        check = (check * 31 + maximum_population(lists[(check * 7 + call) % 1000], 100)) % 1000000007;
    }
    printf("300000 calls: checksum %lld\n", (long long)check);
    return 0;
}
