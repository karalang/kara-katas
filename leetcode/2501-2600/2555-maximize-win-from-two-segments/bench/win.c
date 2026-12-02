// LeetCode #2555 bench, C: the ★ arm (a sliding window plus the best
// window ending before it) over 40 cases of 10^5 prizes, 10 passes.
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>

#define CASES 40
#define PRIZES 100000

static int64_t seed = 2555;

static int64_t next_random(void) {
    seed = (seed * 1103515245 + 12345) % 2147483648;
    return seed / 65536;
}

static int64_t wide_random(void) {
    int64_t a = next_random();
    return a * 32768 + next_random();
}

static int cmp(const void *a, const void *b) {
    int64_t x = *(const int64_t *)a, y = *(const int64_t *)b;
    return (x > y) - (x < y);
}

static int64_t best[PRIZES + 1];

static int64_t maximize_win(const int64_t *prizes, int64_t n, int64_t k) {
    int64_t answer = 0, left = 0;
    best[0] = 0;
    for (int64_t right = 0; right < n; right++) {
        while (prizes[right] - prizes[left] > k) left++;
        int64_t window = right - left + 1;
        if (window + best[left] > answer) answer = window + best[left];
        best[right + 1] = best[right] > window ? best[right] : window;
    }
    return answer;
}

int main(void) {
    static int64_t cases[CASES][PRIZES];
    for (int c = 0; c < CASES; c++) {
        for (int i = 0; i < PRIZES; i++) cases[c][i] = wide_random() % 1000000000 + 1;
        qsort(cases[c], PRIZES, sizeof(int64_t), cmp);
    }
    int64_t check = 0;
    for (int64_t pass = 0; pass < 10; pass++) {
        int64_t start = check % CASES, k = 5000 + pass * 20000;
        for (int64_t i = 0; i < CASES; i++) {
            int64_t a = maximize_win(cases[(start + i) % CASES], PRIZES, k);
            check = (check * 31 + a + pass) % 1000000007;
        }
    }
    printf("10 passes over 40 cases of 100000 prizes: checksum %lld\n", (long long)check);
    return 0;
}
