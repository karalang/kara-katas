/*
 * Bench for LeetCode #3659: the star
 * arm on 120 cases generated in the
 * loop. Each case has n = 25000 values
 * drawn from the LCG seeded 3659 --
 * state = (state * 1103515245 + 12345)
 * % 2147483648, draw = state / 65536 --
 * continuing across cases. The first
 * draw of a case sets k to 500 or 1000
 * by its parity, so the group count is
 * 50 or 25; each value is then
 * 1 + draw % 1000, so a thousand values
 * occur about 25 times each and the
 * largest frequency lands near 40:
 * at k = 500 the answer is true, at
 * k = 1000 false, 57 of the 120 true,
 * and either way every element is
 * counted before the largest frequency
 * is compared, so no case exits early.
 * The work is the per-element hash-map
 * count, on top of the same generation
 * loop every implementation runs.
 * Generation is inside the timed region
 * for every implementation. The sink
 * folds every answer's bit as check =
 * (check * 131 + bit) % 1000000007 and
 * prints "120 cases: checksum N".
 *
 * The C mirror counts in a fixed
 * open-addressing hash table of 4096
 * slots, sized for this workload's at
 * most 1000 distinct values, where
 * the other mirrors' maps grow as
 * needed; the counting itself is the
 * same. Keys are stored shifted by
 * one so a zero slot marks empty.
 */

#include <stdio.h>
#include <string.h>

typedef long long i64;

#define N 25000
#define SLOTS 4096

static i64 nums[N];
static i64 keys[SLOTS];
static i64 counts[SLOTS];

static int partition_array(i64 n, i64 k) {
    if (k < 1 || n == 0 || n % k != 0) return 0;
    memset(keys, 0, sizeof(keys));
    memset(counts, 0, sizeof(counts));
    for (i64 i = 0; i < n; i++) {
        i64 key = nums[i] + 1;
        i64 slot = (key * 2654435761LL) & (SLOTS - 1);
        while (keys[slot] != 0 && keys[slot] != key) {
            slot = (slot + 1) & (SLOTS - 1);
        }
        keys[slot] = key;
        counts[slot] += 1;
    }
    i64 mx = 0;
    for (i64 i = 0; i < SLOTS; i++) {
        if (counts[i] > mx) mx = counts[i];
    }
    return mx <= n / k;
}

static i64 next_random(i64 *state) {
    *state = (*state * 1103515245 + 12345)
        % 2147483648;
    return *state / 65536;
}

int main(void) {
    i64 state = 3659;
    i64 check = 0;
    for (i64 c = 0; c < 120; c++) {
        i64 k = next_random(&state) % 2 == 0
            ? 500 : 1000;
        for (i64 i = 0; i < N; i++) {
            nums[i] = 1
                + next_random(&state) % 1000;
        }
        i64 bit = partition_array(N, k) ? 1 : 0;
        check = (check * 131 + bit)
            % 1000000007;
    }
    printf("120 cases: checksum %lld\n", check);
    return 0;
}
