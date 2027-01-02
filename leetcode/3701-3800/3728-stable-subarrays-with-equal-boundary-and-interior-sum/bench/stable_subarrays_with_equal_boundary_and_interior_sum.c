/* Bench for LeetCode #3728: the star
 * arm on 5000 cases generated in the
 * loop, each a length-200 capacity
 * with values -3..3 (draw % 7 - 3),
 * from the LCG seeded 3728 (state =
 * (state * 1103515245 + 12345) %
 * 2147483648, draw = state / 65536),
 * continuing across cases. Each case
 * runs the prefix-sum plus delayed-
 * insert hash map count; generation
 * is inside the timed region for
 * every implementation. The sink
 * folds each answer with
 * fold(check, ans) = ((check * 131 +
 * ans) % 1000000007 + 1000000007) %
 * 1000000007 and prints "5000 cases:
 * checksum N". */

#include <stdio.h>
#include <string.h>

/* Open-addressing hash table for the
 * (value, prefix) pair keys: at most
 * 200 distinct keys per case in 512
 * slots, cleared per case. */
#define SLOTS 512

static long long table_key_a[SLOTS];
static long long table_key_b[SLOTS];
static long long table_count[SLOTS];
static int table_used[SLOTS];

static unsigned long long mix64(
        unsigned long long x) {
    x ^= x >> 33;
    x *= 0xff51afd7ed558ccdULL;
    x ^= x >> 33;
    return x;
}

static long long *slot_for(long long a,
        long long b) {
    unsigned long long h = mix64(
        (unsigned long long)a * 1000003ULL
        ^ mix64((unsigned long long)b));
    long long i = (long long)(h & (SLOTS - 1));
    while (table_used[i]
            && (table_key_a[i] != a
                || table_key_b[i] != b))
        i = (i + 1) & (SLOTS - 1);
    if (!table_used[i]) {
        table_used[i] = 1;
        table_key_a[i] = a;
        table_key_b[i] = b;
        table_count[i] = 0;
    }
    return &table_count[i];
}

static long long count_stable_subarrays(
        long long *capacity, long long n) {
    long long pref[201];
    pref[0] = 0;
    for (long long i = 0; i < n; i++)
        pref[i + 1] = pref[i] + capacity[i];
    memset(table_used, 0, sizeof table_used);
    long long ans = 0;
    for (long long r = 0; r < n; r++) {
        if (r >= 2) {
            long long l = r - 2;
            *slot_for(capacity[l],
                capacity[l] + pref[l + 1]) += 1;
        }
        ans += *slot_for(capacity[r], pref[r]);
    }
    return ans;
}

static long long next_random(long long *seed) {
    *seed = (*seed * 1103515245LL + 12345)
        % 2147483648LL;
    return *seed / 65536;
}

int main(void) {
    long long seed = 3728;
    long long check = 0;
    for (int c = 0; c < 5000; c++) {
        long long capacity[200];
        for (int t = 0; t < 200; t++)
            capacity[t] =
                next_random(&seed) % 7 - 3;
        check = ((check * 131
            + count_stable_subarrays(
                capacity, 200))
            % 1000000007LL + 1000000007LL)
            % 1000000007LL;
    }
    printf("5000 cases: checksum %lld\n",
        check);
    return 0;
}
