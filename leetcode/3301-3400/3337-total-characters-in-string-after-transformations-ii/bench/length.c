// LeetCode #3337 -- the bench in C, the ★ arm, by matrix powers: one
// transformation is a 26 by 26 matrix whose row for a letter has a 1
// under each of the `nums` letters that come after it, round past `z`.
// Its power `t`, by squaring, has for each letter, summed along its row,
// the length one such letter grows to.
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

#define MOD 1000000007LL
#define CASES 56
#define LETTERS 100000

typedef struct {
    int64_t a[26][26];
} Matrix;

static Matrix multiply(const Matrix *x, const Matrix *y) {
    Matrix out;
    memset(&out, 0, sizeof out);
    for (int i = 0; i < 26; i++)
        for (int k = 0; k < 26; k++)
            if (x->a[i][k] != 0)
                for (int j = 0; j < 26; j++) out.a[i][j] = (out.a[i][j] + x->a[i][k] * y->a[k][j]) % MOD;
    return out;
}

static int64_t length_after_transformations(const char *s, int64_t n, int64_t t, const int64_t *nums) {
    Matrix step, power;
    memset(&step, 0, sizeof step);
    memset(&power, 0, sizeof power);
    for (int c = 0; c < 26; c++)
        for (int64_t j = 1; j <= nums[c]; j++) step.a[c][(c + j) % 26] = 1;
    for (int i = 0; i < 26; i++) power.a[i][i] = 1;
    int64_t left = t;
    while (left > 0) {
        if (left % 2 == 1) power = multiply(&power, &step);
        step = multiply(&step, &step);
        left /= 2;
    }
    int64_t grown[26];
    for (int i = 0; i < 26; i++) {
        grown[i] = 0;
        for (int j = 0; j < 26; j++) grown[i] = (grown[i] + power.a[i][j]) % MOD;
    }
    int64_t total = 0;
    for (int64_t i = 0; i < n; i++) total = (total + grown[s[i] - 'a']) % MOD;
    return total;
}

static int64_t next_random(int64_t *seed) {
    *seed = (*seed * 1103515245 + 12345) % 2147483648LL;
    return *seed / 65536;
}

int main(void) {
    // 56 words of 100000 letters, the constraints' most, each with `nums`
    // from 1 to 25 and 1 to a billion transformations, all drawn before
    // any is answered
    const char *letters = "abcdefghijklmnopqrstuvwxyz";
    int64_t seed = 3337;
    char *words[CASES];
    int64_t nums[CASES][26], ts[CASES];
    for (int c = 0; c < CASES; c++) {
        words[c] = malloc(LETTERS + 1);
        for (int i = 0; i < LETTERS; i++) words[c][i] = letters[next_random(&seed) % 26];
        words[c][LETTERS] = 0;
        for (int i = 0; i < 26; i++) nums[c][i] = 1 + next_random(&seed) % 25;
        int64_t hi = next_random(&seed);
        ts[c] = 1 + (hi * 32768 + next_random(&seed)) % 1000000000;
    }
    int64_t total = 0, check = 0;
    for (int c = 0; c < CASES; c++) {
        int64_t length = length_after_transformations(words[c], LETTERS, ts[c], nums[c]);
        total += length;
        check = (check * 31 + length) % 1000000007;
    }
    printf("%d words of 100000 letters: sum %lld, checksum %lld\n", CASES, (long long)total, (long long)check);
    for (int c = 0; c < CASES; c++) free(words[c]);
    return 0;
}
