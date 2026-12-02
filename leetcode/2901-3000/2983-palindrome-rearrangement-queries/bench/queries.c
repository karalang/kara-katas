// LeetCode #2983: Palindrome Rearrangement Queries -- the bench twin of
// queries.kara: the string folded in half, prefix counts per letter, and
// each query's two pools checked against what the lone free sides ask.
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>

#define COUNT 5
#define N 100000
#define K 100000
#define ROUNDS 2

typedef struct { int64_t lo, hi; } Range;

static int64_t max64(int64_t a, int64_t b) { return a > b ? a : b; }
static int64_t min64(int64_t a, int64_t b) { return a < b ? a : b; }

static int64_t count_in(int64_t **pre, int letter, int64_t lo, int64_t hi) {
    return lo > hi ? 0 : pre[letter][hi + 1] - pre[letter][lo];
}

// the part of [lo, hi] outside [cut_lo, cut_hi], as up to two ranges
static int outside(int64_t lo, int64_t hi, int64_t cut_lo, int64_t cut_hi, Range *parts) {
    if (cut_hi < lo || cut_lo > hi) {
        parts[0] = (Range){lo, hi};
        return 1;
    }
    int k = 0;
    if (lo < cut_lo) parts[k++] = (Range){lo, cut_lo - 1};
    if (cut_hi < hi) parts[k++] = (Range){cut_hi + 1, hi};
    return k;
}

static int64_t mismatched(const int64_t *differ, int64_t lo, int64_t hi) {
    return lo > hi ? 0 : differ[hi + 1] - differ[lo];
}

static void can_make_palindrome_queries(const char *s, int64_t n, int64_t (*queries)[4], int k, char *answers) {
    int64_t m = n / 2;
    int *left = malloc(m * sizeof(int));
    int *right = malloc(m * sizeof(int));
    int64_t *pre_left[26], *pre_right[26];
    for (int c = 0; c < 26; c++) {
        pre_left[c] = calloc(m + 1, sizeof(int64_t));
        pre_right[c] = calloc(m + 1, sizeof(int64_t));
    }
    int64_t *differ = calloc(m + 1, sizeof(int64_t));
    for (int64_t i = 0; i < m; i++) {
        left[i] = s[i] - 'a';
        right[i] = s[n - 1 - i] - 'a';
    }
    for (int64_t i = 0; i < m; i++) {
        for (int c = 0; c < 26; c++) {
            pre_left[c][i + 1] = pre_left[c][i];
            pre_right[c][i + 1] = pre_right[c][i];
        }
        pre_left[left[i]][i + 1] += 1;
        pre_right[right[i]][i + 1] += 1;
        differ[i + 1] = differ[i] + (left[i] != right[i] ? 1 : 0);
    }
    for (int t = 0; t < k; t++) {
        int64_t a = queries[t][0], bb = queries[t][1];
        int64_t c = n - 1 - queries[t][3], d = n - 1 - queries[t][2];
        int64_t shared = mismatched(differ, max64(a, c), min64(bb, d));
        int ok = mismatched(differ, a, bb) + mismatched(differ, c, d) - shared == differ[m];
        Range only_left[2], only_right[2];
        int nl = outside(a, bb, c, d, only_left);
        int nr = outside(c, d, a, bb, only_right);
        for (int letter = 0; letter < 26; letter++) {
            if (!ok) break;
            int64_t pool_left = count_in(pre_left, letter, a, bb);
            int64_t pool_right = count_in(pre_right, letter, c, d);
            int64_t ask_left = 0, ask_right = 0;
            for (int p = 0; p < nl; p++) ask_left += count_in(pre_right, letter, only_left[p].lo, only_left[p].hi);
            for (int p = 0; p < nr; p++) ask_right += count_in(pre_left, letter, only_right[p].lo, only_right[p].hi);
            ok = ask_left <= pool_left && ask_right <= pool_right && pool_left - ask_left == pool_right - ask_right;
        }
        answers[t] = (char)ok;
    }
    for (int c = 0; c < 26; c++) {
        free(pre_left[c]);
        free(pre_right[c]);
    }
    free(differ);
    free(left);
    free(right);
}

static int64_t seed = 2983;

static int64_t next_random(void) {
    seed = (seed * 1103515245 + 12345) % 2147483648LL;
    return seed / 65536;
}

static char *near_palindrome(int64_t n, int64_t alphabet, int64_t flips) {
    int64_t m = n / 2;
    char *b = malloc(n + 1);
    for (int64_t i = 0; i < n; i++) b[i] = 'a';
    b[n] = 0;
    for (int64_t i = 0; i < m; i++) {
        char c = (char)(97 + next_random() % alphabet);
        b[i] = c;
        b[n - 1 - i] = c;
    }
    for (int64_t half = 0; half < 2; half++) {
        int64_t lo = half * m + next_random() % m;
        int64_t hi = lo + next_random() % (half * m + m - lo);
        for (int64_t i = hi; i > lo; i--) {
            int64_t j = lo + next_random() % (i - lo + 1);
            char t = b[i];
            b[i] = b[j];
            b[j] = t;
        }
    }
    for (int64_t f = 0; f < flips; f++) {
        int64_t at = next_random() % n;
        b[at] = (char)(97 + next_random() % alphabet);
    }
    return b;
}

static void some_queries(int64_t n, int k, int64_t (*queries)[4]) {
    int64_t m = n / 2;
    for (int t = 0; t < k; t++) {
        int64_t a = next_random() % m;
        int64_t b = a + next_random() % (m - a);
        int64_t c = m + next_random() % m;
        int64_t d = c + next_random() % (n - c);
        queries[t][0] = a;
        queries[t][1] = b;
        queries[t][2] = c;
        queries[t][3] = d;
    }
}

int main(void) {
    char *strings[COUNT];
    int64_t (*queries[COUNT])[4];
    for (int i = 0; i < COUNT; i++) {
        strings[i] = near_palindrome(N, 3, 0);
        queries[i] = malloc(sizeof(int64_t[4]) * K);
        some_queries(N, K, queries[i]);
    }
    char *answers = malloc(K);
    int64_t check = 0;
    for (int64_t round = 0; round < ROUNDS; round++) {
        for (int i = 0; i < COUNT; i++) {
            can_make_palindrome_queries(strings[i], N, queries[i], K, answers);
            for (int t = 0; t < K; t++) check = (check * 31 + (answers[t] ? 2 : 1) + round) % 1000000007;
        }
    }
    printf("%d strings of %d letters with %d queries, %d rounds: checksum %lld\n", COUNT, N, K, ROUNDS, (long long)check);
    for (int i = 0; i < COUNT; i++) {
        free(strings[i]);
        free(queries[i]);
    }
    free(answers);
    return 0;
}
