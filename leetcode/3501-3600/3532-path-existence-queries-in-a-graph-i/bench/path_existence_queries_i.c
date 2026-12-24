// LeetCode #3532 bench -- C: the star
// arm (component labels from one scan)
// on 100 instances of n = 50000 with
// 50000 queries each. nums[i] = i + 4 *
// (i / 100) + start, so gaps are 1
// inside each block of 100 nodes and 5
// across a block boundary; with
// max_diff = 1 the components are
// exactly those blocks. start is drawn
// per instance from the LCG (seed 3532,
// taken mod 1000). Queries take u =
// (start + i * 99991) % 50000 (a coprime
// step, so u permutes the nodes) and
// v = u + offset with offset =
// (i * 37 + start) % 201 - 100, clamped
// to 0..49999, so about half the
// queries stay inside one block.
// Generation is inside the timed
// region. The checksum folds in each
// instance's true count. nums, queries,
// labels, and answers live in flat
// arrays.
#include <stdio.h>

#define N 50000
#define QUERIES 50000

static long long nums[N];
static long long us[QUERIES];
static long long vs[QUERIES];
static long long label[N];
static unsigned char answer[QUERIES];

static long long path_existence_queries_i(
        long long max_diff) {
    long long current = 0;
    for (int i = 0; i < N; i++) {
        if (i > 0 && nums[i] - nums[i - 1] > max_diff)
            current += 1;
        label[i] = current;
    }
    long long true_count = 0;
    for (int i = 0; i < QUERIES; i++) {
        answer[i] = label[us[i]] == label[vs[i]];
        if (answer[i])
            true_count += 1;
    }
    return true_count;
}

static long long next_random(long long *seed) {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    return *seed / 65536;
}

static long long fold_answer(long long check,
                             long long answer) {
    return (check * 131 + answer + 1) % 1000000007;
}

int main(void) {
    long long seed = 3532;
    long long check = 0;
    for (int instance = 0; instance < 100; instance++) {
        long long start = next_random(&seed) % 1000;
        for (int i = 0; i < N; i++)
            nums[i] = i + 4 * (i / 100) + start;
        for (int i = 0; i < QUERIES; i++) {
            long long u =
                (start + (long long)i * 99991) % 50000;
            long long offset =
                ((long long)i * 37 + start) % 201 - 100;
            long long v = u + offset;
            if (v < 0)
                v = 0;
            if (v > 49999)
                v = 49999;
            us[i] = u;
            vs[i] = v;
        }
        check = fold_answer(
            check, path_existence_queries_i(1));
    }
    printf("100 instances: checksum %lld\n", check);
    return 0;
}
