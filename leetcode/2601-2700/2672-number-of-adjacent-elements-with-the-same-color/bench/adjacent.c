// LeetCode #2672: Number of Adjacent Elements With the Same Color -- the ★
// arm in C, benched: a count of equal coloured pairs, each paint taking
// away the place's old pairs and adding its new ones; the same workload as
// adjacent.kara.

#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>

static void color_the_array(int64_t n, const int64_t *qi, const int64_t *qc, int64_t q, int64_t *answer) {
    int64_t *colors = calloc(n, sizeof(int64_t));
    int64_t pairs = 0;
    for (int64_t k = 0; k < q; k++) {
        int64_t i = qi[k], c = qc[k];
        if (colors[i] != 0) {
            if (i > 0 && colors[i - 1] == colors[i]) pairs--;
            if (i + 1 < n && colors[i + 1] == colors[i]) pairs--;
        }
        colors[i] = c;
        if (i > 0 && colors[i - 1] == c) pairs++;
        if (i + 1 < n && colors[i + 1] == c) pairs++;
        answer[k] = pairs;
    }
    free(colors);
}

static int64_t next_random(int64_t *seed) {
    *seed = (*seed * 1103515245 + 12345) % 2147483648LL;
    return *seed / 65536;
}

static int64_t place(int64_t *seed, int64_t n) {
    int64_t a = next_random(seed);
    int64_t b = next_random(seed);
    return (a * 32768 + b) % n;
}

int main(void) {
    int64_t n = 200000, q = 1000000, seed = 2672;
    int64_t *qi = malloc(sizeof(int64_t) * q), *qc = malloc(sizeof(int64_t) * q);
    int64_t *answer = malloc(sizeof(int64_t) * q);
    for (int64_t k = 0; k < q; k++) {
        qi[k] = place(&seed, n);
        qc[k] = next_random(&seed) % 4 + 1;
    }
    int64_t check = 0;
    for (int64_t pass = 0; pass < 20; pass++) {
        for (int r = 0; r < 1000; r++) {
            int64_t k = place(&seed, q);
            int64_t i = place(&seed, n);
            int64_t c = next_random(&seed) % 4 + 1;
            qi[k] = i;
            qc[k] = c;
        }
        color_the_array(n, qi, qc, q, answer);
        int64_t total = 0;
        for (int64_t j = 0; j < q; j++) total += answer[j];
        check = (check * 1009 + total + pass) % 1000000007;
        for (int64_t j = 0; j < q; j += 1000) check = (check * 31 + answer[j]) % 1000000007;
    }
    printf("20 passes over 1000000 queries on 200000 places: checksum %lld\n", (long long)check);
    free(qi);
    free(qc);
    free(answer);
    return 0;
}
