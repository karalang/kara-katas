// LeetCode #1865: Finding Pairs With a Certain Sum -- the bench in C: the
// same ★ algorithm and workload as find_sum_pairs.kara, the counts in an
// open-addressing hash table.
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>

#define SLOTS (1 << 20)

static int64_t keys[SLOTS];
static int64_t vals[SLOTS];
static char used[SLOTS];

static uint64_t mix(uint64_t x) {
    x ^= x >> 33;
    x *= 0xff51afd7ed558ccdULL;
    x ^= x >> 33;
    return x;
}

static int64_t *slot(int64_t k, int insert) {
    uint64_t i = mix((uint64_t)k) & (SLOTS - 1);
    while (used[i]) {
        if (keys[i] == k) return &vals[i];
        i = (i + 1) & (SLOTS - 1);
    }
    if (!insert) return NULL;
    used[i] = 1;
    keys[i] = k;
    vals[i] = 0;
    return &vals[i];
}

static int64_t nums1[1000];
static int64_t nums2[100000];

static void add(int64_t index, int64_t val) {
    int64_t old = nums2[index];
    *slot(old, 1) -= 1;
    nums2[index] = old + val;
    *slot(old + val, 1) += 1;
}

static int64_t count(int64_t tot) {
    int64_t pairs = 0;
    for (int i = 0; i < 1000; i++) {
        int64_t *c = slot(tot - nums1[i], 0);
        if (c) pairs += *c;
    }
    return pairs;
}

static int64_t seed = 1865;

static int64_t next_random(void) {
    seed = (seed * 1103515245 + 12345) % 2147483648LL;
    return seed / 65536;
}

int main(void) {
    for (int i = 0; i < 1000; i++) nums1[i] = 1 + next_random() % 1000;
    for (int i = 0; i < 100000; i++) nums2[i] = 1 + next_random() % 1000;
    for (int i = 0; i < 100000; i++) *slot(nums2[i], 1) += 1;
    int64_t check = 0;
    for (int64_t call = 0; call < 400000; call++) {
        int64_t r = check * 7 + call;
        if (r % 2 == 0) {
            add(r % 100000, 1 + r % 1000);
            check = (check * 31 + 1) % 1000000007;
        } else {
            check = (check * 31 + count(2 + r % 2000)) % 1000000007;
        }
    }
    printf("400000 calls: checksum %lld\n", (long long)check);
    return 0;
}
