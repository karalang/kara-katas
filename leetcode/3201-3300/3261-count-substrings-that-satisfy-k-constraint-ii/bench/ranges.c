// LeetCode #3261 -- a sliding window gives, for each right end i, the
// smallest left end left[i] whose substring to i satisfies the
// k-constraint; left never moves back. In a range [l, r] the right ends
// whose left[i] falls before l count every start from l, i - l + 1 of
// them, and they come first since left only grows; the rest count
// i - left[i] + 1, summed from a prefix table. A binary search finds
// the boundary. O(n + q log n)

#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

#define CASES 12
#define LEN 100000
#define QUERIES 100000

static int64_t seed = 3261;

static int64_t next_random(void) {
    seed = (seed * 1103515245 + 12345) % 2147483648LL;
    return seed / 65536;
}

// writes one answer per range into answers
static void count_k_constraint_substrings(const char *s, int64_t k, int64_t **queries, int64_t q, int64_t *answers) {
    int64_t n = (int64_t)strlen(s);
    char *digits = malloc(n);
    memcpy(digits, s, n);
    int64_t *left = calloc(n, sizeof(int64_t));
    // prefix[i]: the sum of i - left[i] + 1 over right ends before i
    int64_t *prefix = calloc(n + 1, sizeof(int64_t));
    int64_t count[2] = {0, 0};
    int64_t start = 0;
    for (int64_t i = 0; i < n; i++) {
        count[digits[i] == '1' ? 1 : 0]++;
        while (count[0] > k && count[1] > k) {
            count[digits[start] == '1' ? 1 : 0]--;
            start++;
        }
        left[i] = start;
        prefix[i + 1] = prefix[i] + i - start + 1;
    }
    for (int64_t j = 0; j < q; j++) {
        int64_t l = queries[j][0], r = queries[j][1];
        // the first right end in l .. r whose left end is at or after l
        int64_t low = l, high = r + 1;
        while (low < high) {
            int64_t middle = (low + high) / 2;
            if (left[middle] >= l)
                high = middle;
            else
                low = middle + 1;
        }
        int64_t cut = low;
        // right ends l .. cut - 1 count 1, 2, .., cut - l starts
        int64_t length = cut - l;
        answers[j] = length * (length + 1) / 2 + prefix[r + 1] - prefix[cut];
    }
    free(prefix);
    free(left);
    free(digits);
}

static char *digits_of(int64_t count, int64_t one_in) {
    // each digit a 1 one time in one_in, else a 0
    char *s = malloc(count + 1);
    for (int64_t i = 0; i < count; i++) s[i] = next_random() % one_in == 0 ? '1' : '0';
    s[count] = 0;
    return s;
}

static int64_t **random_queries(int64_t n, int64_t count) {
    // count ranges [l, r] inside 0 .. n - 1, each its own small array; a
    // bound is drawn from two random numbers, since one reaches only 32767
    int64_t **queries = malloc(sizeof(int64_t *) * count);
    for (int64_t j = 0; j < count; j++) {
        int64_t x = next_random();
        int64_t y = next_random();
        int64_t a = (x * 32768 + y) % n;
        x = next_random();
        y = next_random();
        int64_t b = (x * 32768 + y) % n;
        queries[j] = malloc(sizeof(int64_t) * 2);
        queries[j][0] = a < b ? a : b;
        queries[j][1] = a < b ? b : a;
    }
    return queries;
}

int main(void) {
    // 12 strings of 100000 digits with 100000 ranges each, the
    // constraints' most, a 1 one time in 1 to 4, k from 1 to 100, all
    // drawn before any is answered
    char *strings[CASES];
    int64_t ks[CASES];
    int64_t **queries[CASES];
    for (int c = 0; c < CASES; c++) {
        int64_t one_in = 1 + next_random() % 4;
        strings[c] = digits_of(LEN, one_in);
        ks[c] = 1 + next_random() % 100;
        queries[c] = random_queries(LEN, QUERIES);
    }
    int64_t total = 0, check = 0;
    for (int c = 0; c < CASES; c++) {
        int64_t *answers = malloc(sizeof(int64_t) * QUERIES);
        count_k_constraint_substrings(strings[c], ks[c], queries[c], QUERIES, answers);
        for (int64_t j = 0; j < QUERIES; j++) {
            total += answers[j];
            check = (check * 31 + answers[j]) % 1000000007;
        }
        free(answers);
    }
    for (int c = 0; c < CASES; c++) {
        for (int64_t j = 0; j < QUERIES; j++) free(queries[c][j]);
        free(queries[c]);
        free(strings[c]);
    }
    printf("12 strings of 100000 digits, 100000 ranges each: substring sum %lld, checksum %lld\n", (long long)total,
           (long long)check);
    return 0;
}
