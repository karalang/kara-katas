// LeetCode #3572 bench -- C: the
// star arm (best y per x in a hash
// map, then the three largest per-x
// bests summed, -1 below three
// distinct x) on 200 cases of length
// 100000 generated in the loop from
// the LCG (seed 3572): each index
// draws x in 1..1000 first, then y
// in 1..1000000, so about 1000
// distinct x values per case and the
// map does the work. Generation is
// inside the timed region. The
// checksum folds in every answer as
// check = (check * 131 + got + 1) %
// 1000000007 (the +1 keeps a -1
// answer's contribution nonnegative).
// C has no hash table in the
// standard library, so the map is
// the small open-addressing table
// below (multiplicative hash, linear
// probing, key 0 marks an empty slot
// since x >= 1); x is drawn from
// 1..1000, bounding distinct keys at
// 1000, far under the table size, so
// no growth is needed.

#include <stdio.h>
#include <string.h>

#define N 100000
#define TABLE_SIZE 4096

typedef struct {
    long long key;
    long long value;
} Entry;

static Entry best[TABLE_SIZE];
static long long xs[N];
static long long ys[N];

static long long max_y_sum(void) {
    memset(best, 0, sizeof(best));
    for (long long i = 0; i < N; i++) {
        unsigned long long h =
            (unsigned long long)xs[i]
                * 2654435761ULL;
        long long slot =
            (long long)(h % TABLE_SIZE);
        while (best[slot].key != 0
                && best[slot].key != xs[i])
            slot = (slot + 1) % TABLE_SIZE;
        if (best[slot].key == 0) {
            best[slot].key = xs[i];
            best[slot].value = ys[i];
        } else if (ys[i] > best[slot].value) {
            best[slot].value = ys[i];
        }
    }
    long long top1 = -1, top2 = -1, top3 = -1;
    long long distinct = 0;
    for (long long s = 0; s < TABLE_SIZE;
            s++) {
        if (best[s].key == 0) continue;
        distinct++;
        long long v = best[s].value;
        if (v > top1) {
            top3 = top2; top2 = top1;
            top1 = v;
        } else if (v > top2) {
            top3 = top2; top2 = v;
        } else if (v > top3) {
            top3 = v;
        }
    }
    if (distinct < 3) return -1;
    return top1 + top2 + top3;
}

static long long next_random(long long *seed) {
    *seed = (*seed * 1103515245 + 12345)
        % 2147483648LL;
    return *seed / 65536;
}

int main(void) {
    long long seed = 3572;
    long long check = 0;
    for (long long c = 0; c < 200; c++) {
        for (long long i = 0; i < N; i++) {
            xs[i] = 1
                + next_random(&seed) % 1000;
            ys[i] = 1
                + next_random(&seed) % 1000000;
        }
        long long got = max_y_sum();
        check = (check * 131 + got + 1)
            % 1000000007LL;
    }
    printf("200 cases: checksum %lld\n",
           check);
    return 0;
}
