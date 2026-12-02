// LeetCode #1855: Maximum Distance Between a Pair of Values -- the bench
// in C: the ★ arm over 400 calls on 20 lists of 10^5 numbers, built once,
// each falling from 10^5 by 0 to 1 a step for the first ten and by 0 to 2
// for the rest, each call's two lists drawn from the checksum so far. Each
// call is handed pointers to the lists, not copies.
#include <stdint.h>
#include <stdio.h>

static int64_t max_distance(const int64_t *nums1, int64_t n1, const int64_t *nums2, int64_t n2) {
    int64_t best = 0, i = 0, j = 0;
    while (i < n1 && j < n2) {
        if (nums1[i] > nums2[j]) {
            i += 1;
        } else {
            if (j - i > best) best = j - i;
            j += 1;
        }
    }
    return best;
}

static int64_t seed = 1855;

static int64_t next_random(void) {
    seed = (seed * 1103515245 + 12345) % 2147483648LL;
    return seed / 65536;
}

static int64_t lists[20][100000];

int main(void) {
    for (int l = 0; l < 20; l++) {
        int64_t step = l < 10 ? 2 : 3;
        int64_t at = 100000;
        for (int i = 0; i < 100000; i++) {
            at = at - next_random() % step;
            if (at < 1) at = 1;
            lists[l][i] = at;
        }
    }
    int64_t check = 0;
    for (int64_t call = 0; call < 400; call++) {
        int64_t a = (check + call) % 20;
        int64_t b = (check * 7 + call) % 20;
        check = (check * 31 + max_distance(lists[a], 100000, lists[b], 100000)) % 1000000007;
    }
    printf("400 calls: checksum %lld\n", (long long)check);
    return 0;
}
