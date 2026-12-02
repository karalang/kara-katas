// LeetCode #1985 bench: ten arrays of 10^4 numbers of 1 to 100 digits
// drawn once; then 300 calls of the ★ arm, each on the array and with the
// k the checksum so far picks, the answer's digits folded into the
// checksum.

#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

typedef struct {
    size_t len;
    char *text;
} Number;

// larger first: a longer number is the larger, and two of one length
// compare as text
static int larger_first(const void *pa, const void *pb) {
    const Number *a = pa, *b = pb;
    if (a->len != b->len) return a->len < b->len ? 1 : -1;
    return -memcmp(a->text, b->text, a->len);
}

// the answer copied into `out`
static void kth_largest_number(const Number *nums, int n, int k, char *out) {
    // the numbers sorted from the largest down without reading them as
    // integers, which 100 digits would overflow: with no leading zeros a
    // longer number is the larger, and two of one length compare as text
    Number *sorted = malloc(n * sizeof(Number));
    for (int i = 0; i < n; i++) {
        sorted[i].len = nums[i].len;
        sorted[i].text = malloc(nums[i].len + 1);
        memcpy(sorted[i].text, nums[i].text, nums[i].len + 1);
    }
    qsort(sorted, n, sizeof(Number), larger_first);
    memcpy(out, sorted[k - 1].text, sorted[k - 1].len + 1);
    for (int i = 0; i < n; i++) free(sorted[i].text);
    free(sorted);
}

static int64_t seed = 1985;

static int64_t next_random(void) {
    seed = (seed * 1103515245 + 12345) % 2147483648;
    return seed / 65536;
}

int main(void) {
    enum { N = 10000 };
    static Number sets[10][N];
    for (int s = 0; s < 10; s++) {
        for (int j = 0; j < N; j++) {
            int64_t len = 1 + next_random() % 100;
            char *t = malloc(len + 1);
            for (int64_t i = 0; i < len; i++) {
                int64_t low = (i == 0 && len > 1) ? 1 : 0;
                t[i] = (char)('0' + low + next_random() % (10 - low));
            }
            t[len] = 0;
            sets[s][j].len = (size_t)len;
            sets[s][j].text = t;
        }
    }
    int64_t check = 0;
    char answer[101];
    for (int c = 0; c < 300; c++) {
        int k = (int)(1 + check % N);
        kth_largest_number(sets[check % 10], N, k, answer);
        for (char *p = answer; *p; p++) check = (check * 31 + (unsigned char)*p) % 1000000007;
    }
    printf("300 calls: checksum %lld\n", (long long)check);
    return 0;
}
