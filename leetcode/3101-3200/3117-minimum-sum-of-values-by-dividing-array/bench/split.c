// LeetCode #3117 bench -- the ★ arm: a memoized search over (place,
// piece, AND so far), the piece either going on or ending where its AND
// meets the target.
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

// the memo: open addressing on (i, j, AND so far)
typedef struct { long i, j; long long so_far, answer; int used; } slot;
static slot *table;
static long capacity;

static unsigned long hash3(long i, long j, long long so_far) {
    unsigned long h = (unsigned long)i * 0x9E3779B97F4A7C15UL;
    h ^= (unsigned long)j * 0xC2B2AE3D27D4EB4FUL + (h << 6) + (h >> 2);
    h ^= (unsigned long)so_far * 0x165667B19E3779F9UL + (h << 6) + (h >> 2);
    return h;
}

static slot *find(long i, long j, long long so_far) {
    unsigned long at = hash3(i, j, so_far) & (capacity - 1);
    while (table[at].used && !(table[at].i == i && table[at].j == j && table[at].so_far == so_far)) at = (at + 1) & (capacity - 1);
    return &table[at];
}

static const long long *nums, *targets;
static long n, m;

static long long best(long i, long j, long long so_far) {
    if (j == m) return i == n ? 0 : -1;
    if (i == n) return -1;
    slot *s = find(i, j, so_far);
    if (s->used) return s->answer;
    long long here = so_far & nums[i];
    long long answer = -1;
    if ((here & targets[j]) == targets[j]) {
        long long go_on = best(i + 1, j, here);
        if (go_on != -1) answer = go_on;
        if (here == targets[j]) {
            long long end = best(i + 1, j + 1, -1);
            if (end != -1 && (answer == -1 || end + nums[i] < answer)) answer = end + nums[i];
        }
    }
    s = find(i, j, so_far);
    s->used = 1; s->i = i; s->j = j; s->so_far = so_far; s->answer = answer;
    return answer;
}

static long long minimum_value_sum(const long long *a, long length, const long long *t, long pieces) {
    nums = a; n = length; targets = t; m = pieces;
    memset(table, 0, sizeof(slot) * capacity);
    return best(0, 0, -1);
}

static long long seed = 3117;
static long long next_random(void) {
    seed = (seed * 1103515245 + 12345) % 2147483648LL;
    return seed / 65536;
}

// a split that exists: m pieces cut at random, each piece's AND the
// target, then the array maybe disturbed at one place
static void planted(long length, long pieces, long long *a, long long *t) {
    for (long i = 0; i < length; i++) {
        long long low = next_random() % 64;
        a[i] = 1 + low + 64 * (next_random() % 4);
    }
    long cuts[64];
    long have = 1;
    cuts[0] = 0;
    while (have < pieces) {
        long c = 1 + next_random() % (length - 1);
        int seen = 0;
        for (long k = 0; k < have; k++)
            if (cuts[k] == c) seen = 1;
        if (!seen) cuts[have++] = c;
    }
    for (long x = 1; x < have; x++)
        for (long y = x; y > 0 && cuts[y - 1] > cuts[y]; y--) { long s = cuts[y]; cuts[y] = cuts[y - 1]; cuts[y - 1] = s; }
    cuts[have] = length;
    for (long p = 0; p < pieces; p++) {
        long long v = -1;
        for (long k = cuts[p]; k < cuts[p + 1]; k++) v &= a[k];
        t[p] = v;
    }
    if (next_random() % 4 == 0) {
        long at = next_random() % length;
        a[at] = next_random() % 256;
    }
}

int main(void) {
    const int count = 48;
    const long length = 3000, pieces = 10;
    // planted splits, a quarter disturbed at one place
    long long *arrays = malloc(sizeof(long long) * count * length);
    long long *goals = malloc(sizeof(long long) * count * pieces);
    for (int c = 0; c < count; c++) planted(length, pieces, arrays + c * length, goals + c * pieces);
    capacity = 1L << 20;
    table = malloc(sizeof(slot) * capacity);
    long long check = 0;
    for (int c = 0; c < count; c++) check = (check * 31 + minimum_value_sum(arrays + c * length, length, goals + c * pieces, pieces) + 1) % 1000000007;
    printf("%d arrays of %ld values in %ld pieces: checksum %lld\n", count, length, pieces, check);
    free(table); free(goals); free(arrays);
    return 0;
}
