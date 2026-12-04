// LeetCode #1386 bench -- C: the ★ arm: the taken seats of each row that
// has any kept as a bit mask in an open-addressing hash table; such a row
// holds two groups when seats 2 to 9 are free, else one when the left,
// middle or right block is; every other row holds two.

#include <stdint.h>
#include <stdio.h>
#include <string.h>

#define K 10000
#define ROWS 4000
#define SLOTS 32768

static int reserved[K][2];
static int keys[SLOTS], masks[SLOTS];
static unsigned char used[SLOTS];
static unsigned char taken[10 * ROWS];

static int max_number_of_families(int n) {
    memset(used, 0, sizeof used);
    int count = 0;
    for (int i = 0; i < K; i++) {
        int row = reserved[i][0];
        unsigned h = ((unsigned)row * 2654435761u) & (SLOTS - 1);
        while (used[h] && keys[h] != row) h = (h + 1) & (SLOTS - 1);
        if (!used[h]) {
            used[h] = 1;
            keys[h] = row;
            masks[h] = 0;
            count++;
        }
        masks[h] |= 1 << reserved[i][1];
    }
    const int left = 0x3c, middle = 0xf0, right = 0x3c0;
    int groups = 2 * (n - count);
    for (int h = 0; h < SLOTS; h++) {
        if (!used[h]) continue;
        int mask = masks[h];
        if ((mask & (left | right)) == 0) groups += 2;
        else if ((mask & left) == 0 || (mask & middle) == 0 || (mask & right) == 0) groups += 1;
    }
    return groups;
}

static int64_t next_random(int64_t *seed) {
    *seed = (*seed * 1103515245 + 12345) % 2147483648LL;
    return *seed / 65536;
}

int main(void) {
    int64_t seed = 1386;
    int have = 0;
    while (have < K) {
        int64_t at = next_random(&seed) % (10 * ROWS);
        if (!taken[at]) {
            taken[at] = 1;
            reserved[have][0] = (int)(at / 10 + 1);
            reserved[have][1] = (int)(at % 10 + 1);
            have++;
        }
    }
    int64_t check = 0;
    for (int round = 0; round < 1000; round++) {
        seed = (seed + check) % 2147483648LL;
        int i = (int)(next_random(&seed) % K);
        int64_t at = next_random(&seed) % (10 * ROWS);
        if (!taken[at]) {
            taken[(reserved[i][0] - 1) * 10 + reserved[i][1] - 1] = 0;
            taken[at] = 1;
            reserved[i][0] = (int)(at / 10 + 1);
            reserved[i][1] = (int)(at % 10 + 1);
        }
        check = (check * 131 + max_number_of_families(1000000000)) % 1000000007;
    }
    printf("1000 rounds over 10^4 seats in 10^9 rows: checksum %lld\n", (long long)check);
    return 0;
}
