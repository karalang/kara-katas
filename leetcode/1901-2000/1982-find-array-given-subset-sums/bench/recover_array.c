// LeetCode #1982 bench: ten arrays of 15 values from -666 to 666, each
// array's 32768 subset sums shuffled, drawn once; then 300 calls of the ★
// arm, each on the sums the checksum so far picks, the values it finds
// folded into the checksum in the order found.

#include <stdbool.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

static int cmp(const void *a, const void *b) {
    int64_t x = *(const int64_t *)a, y = *(const int64_t *)b;
    return (x > y) - (x < y);
}

// the values found written to `answer`
static void recover_array(int n, const int64_t *sums, int64_t len, int64_t *answer) {
    // the two smallest sums differ by the smallest magnitude `d` among the
    // values; the sums split into those without that value and those with
    // it, paired off from the smallest up by two pointers over the sorted
    // list. The value is `d` when the half without it still holds a zero,
    // and `-d` otherwise, and the search goes on in the half that does
    int64_t *cur = malloc(len * sizeof(int64_t));
    int64_t *without = malloc(len / 2 * sizeof(int64_t));
    int64_t *with = malloc(len / 2 * sizeof(int64_t));
    bool *used = malloc(len);
    memcpy(cur, sums, len * sizeof(int64_t));
    qsort(cur, len, sizeof(int64_t), cmp);
    for (int k = 0; k < n; k++) {
        int64_t d = cur[1] - cur[0];
        memset(used, 0, len);
        int64_t half = 0, j = 0;
        for (int64_t i = 0; i < len; i++) {
            if (used[i]) continue;
            used[i] = true;
            if (j <= i) j = i + 1;
            while (used[j] || cur[j] != cur[i] + d) j++;
            used[j] = true;
            without[half] = cur[i];
            with[half] = cur[j];
            half++;
        }
        bool zero = false;
        for (int64_t i = 0; i < half; i++) {
            if (without[i] == 0) {
                zero = true;
                break;
            }
        }
        answer[k] = zero ? d : -d;
        memcpy(cur, zero ? without : with, half * sizeof(int64_t));
        len = half;
    }
    free(cur);
    free(without);
    free(with);
    free(used);
}

static int64_t seed = 1982;

static int64_t next_random(void) {
    seed = (seed * 1103515245 + 12345) % 2147483648;
    return seed / 65536;
}

int main(void) {
    enum { N = 15, LEN = 1 << 15 };
    static int64_t sets[10][LEN];
    for (int s = 0; s < 10; s++) {
        int64_t *sums = sets[s];
        int64_t len = 1;
        sums[0] = 0;
        for (int k = 0; k < N; k++) {
            int64_t v = next_random() % 1333 - 666;
            for (int64_t i = 0; i < len; i++) sums[len + i] = sums[i] + v;
            len *= 2;
        }
        for (int64_t i = len - 1; i > 0; i--) {
            int64_t j = next_random() % (i + 1);
            int64_t t = sums[i];
            sums[i] = sums[j];
            sums[j] = t;
        }
    }
    int64_t check = 0, answer[N];
    for (int c = 0; c < 300; c++) {
        recover_array(N, sets[check % 10], LEN, answer);
        for (int k = 0; k < N; k++) check = (check * 31 + answer[k] + 667) % 1000000007;
    }
    printf("300 calls: checksum %lld\n", (long long)check);
    return 0;
}
