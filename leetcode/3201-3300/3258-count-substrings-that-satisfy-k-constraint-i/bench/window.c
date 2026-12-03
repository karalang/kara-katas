// LeetCode #3258 -- a sliding window: a substring that satisfies the
// k-constraint still does with a digit dropped from its left, so for
// each right end the valid left ends form a run up to it. The window
// keeps a count of each digit and drops digits from its left while both
// counts are over k; every left end inside it counts. O(n)

#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

#define CASES 200000
#define LEN 50

static int64_t seed = 3258;

static int64_t next_random(void) {
    seed = (seed * 1103515245 + 12345) % 2147483648LL;
    return seed / 65536;
}

static int64_t count_k_constraint_substrings(const char *s, int64_t k) {
    // the digits copied out first, as the other languages collect them
    int64_t n = (int64_t)strlen(s);
    char *digits = malloc(n);
    memcpy(digits, s, n);
    int64_t count[2] = {0, 0};
    int64_t left = 0, total = 0;
    for (int64_t right = 0; right < n; right++) {
        count[digits[right] == '1' ? 1 : 0]++;
        while (count[0] > k && count[1] > k) {
            count[digits[left] == '1' ? 1 : 0]--;
            left++;
        }
        total += right - left + 1;
    }
    free(digits);
    return total;
}

static char *digits_of(int64_t count, int64_t one_in) {
    // each digit a 1 one time in one_in, else a 0
    char *s = malloc(count + 1);
    for (int64_t i = 0; i < count; i++) s[i] = next_random() % one_in == 0 ? '1' : '0';
    s[count] = 0;
    return s;
}

int main(void) {
    // 200000 strings of 50 digits, the constraints' most, a 1 one time in
    // 1 to 4, each with k from 1 to 10, all drawn before any is answered
    char **strings = malloc(sizeof(char *) * CASES);
    int64_t *ks = malloc(sizeof(int64_t) * CASES);
    for (int c = 0; c < CASES; c++) {
        int64_t one_in = 1 + next_random() % 4;
        strings[c] = digits_of(LEN, one_in);
        ks[c] = 1 + next_random() % 10;
    }
    int64_t total = 0, check = 0;
    for (int c = 0; c < CASES; c++) {
        int64_t substrings = count_k_constraint_substrings(strings[c], ks[c]);
        total += substrings;
        check = (check * 31 + substrings + ks[c]) % 1000000007;
    }
    for (int c = 0; c < CASES; c++) free(strings[c]);
    free(strings);
    free(ks);
    printf("200000 strings of 50 digits: substring sum %lld, checksum %lld\n", (long long)total, (long long)check);
    return 0;
}
