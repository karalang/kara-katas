/*
 * Bench for LeetCode #3597: the star
 * arm on 20 cases of 100000 lowercase
 * letters each (the constraint ceiling
 * length), generated in the loop.
 * Letters are uniform in "a".."z" from
 * the LCG seeded 3597 -- state = (state
 * * 1103515245 + 12345) % 2147483648,
 * draw = state / 65536, letter = "a" +
 * draw % 26 -- with the state carried
 * across cases, so each case is a fresh
 * ceiling-length string and the seen
 * set starts empty for every case.
 * Generation is inside the timed region
 * for every implementation. The sink
 * folds every answer as check = (check
 * * 131 + got) % 1000000007, folding
 * first the segment count, then for
 * each segment its length and its
 * letter codes ("a" is 1, up to "z" is
 * 26), and prints "20 cases: checksum
 * N".
 */

#include <stdio.h>
#include <stdlib.h>
#include <string.h>

typedef long long i64;

/* Open-addressing hash set of owned strings,
 * the C spelling of the star arm's
 * Set[String]: FNV-1a hashing, linear
 * probing, doubling at 70% load. */
typedef struct {
    char **keys;
    size_t *lens;
    size_t cap;
    size_t count;
} Set;

static unsigned long long hash_bytes(
        const char *s, size_t n) {
    unsigned long long h =
        1469598103934665603ULL;
    for (size_t i = 0; i < n; i++) {
        h ^= (unsigned char)s[i];
        h *= 1099511628211ULL;
    }
    return h;
}

static void set_init(Set *set, size_t cap) {
    set->cap = cap;
    set->count = 0;
    set->keys = calloc(cap, sizeof(char *));
    set->lens = calloc(cap, sizeof(size_t));
}

static int set_contains(Set *set,
        const char *s, size_t n) {
    size_t mask = set->cap - 1;
    size_t i = (size_t)hash_bytes(s, n) & mask;
    while (set->keys[i] != NULL) {
        if (set->lens[i] == n
                && memcmp(set->keys[i], s, n)
                    == 0) {
            return 1;
        }
        i = (i + 1) & mask;
    }
    return 0;
}

static void set_grow(Set *set) {
    Set bigger;
    set_init(&bigger, set->cap * 2);
    size_t mask = bigger.cap - 1;
    for (size_t j = 0; j < set->cap; j++) {
        if (set->keys[j] == NULL) continue;
        size_t i = (size_t)hash_bytes(
            set->keys[j], set->lens[j]) & mask;
        while (bigger.keys[i] != NULL) {
            i = (i + 1) & mask;
        }
        bigger.keys[i] = set->keys[j];
        bigger.lens[i] = set->lens[j];
        bigger.count++;
    }
    free(set->keys);
    free(set->lens);
    *set = bigger;
}

static void set_insert(Set *set,
        const char *s, size_t n) {
    if ((set->count + 1) * 10 >= set->cap * 7) {
        set_grow(set);
    }
    size_t mask = set->cap - 1;
    size_t i = (size_t)hash_bytes(s, n) & mask;
    while (set->keys[i] != NULL) {
        i = (i + 1) & mask;
    }
    set->keys[i] = malloc(n + 1);
    memcpy(set->keys[i], s, n);
    set->keys[i][n] = '\0';
    set->lens[i] = n;
    set->count++;
}

static void set_free(Set *set) {
    for (size_t i = 0; i < set->cap; i++) {
        free(set->keys[i]);
    }
    free(set->keys);
    free(set->lens);
}

typedef struct {
    char **items;
    size_t *lens;
    size_t len;
    size_t cap;
} Vec;

static void vec_push(Vec *vec,
        const char *s, size_t n) {
    if (vec->len == vec->cap) {
        vec->cap = vec->cap ? vec->cap * 2 : 1024;
        vec->items = realloc(vec->items,
            vec->cap * sizeof(char *));
        vec->lens = realloc(vec->lens,
            vec->cap * sizeof(size_t));
    }
    vec->items[vec->len] = malloc(n + 1);
    memcpy(vec->items[vec->len], s, n);
    vec->items[vec->len][n] = '\0';
    vec->lens[vec->len] = n;
    vec->len++;
}

static Vec partition_string(
        const char *s, size_t n) {
    Set seen;
    set_init(&seen, 65536);
    Vec ans = {NULL, NULL, 0, 0};
    char *cur = NULL;
    size_t cur_len = 0;
    size_t cur_cap = 0;
    for (size_t i = 0; i < n; i++) {
        if (cur_len == cur_cap) {
            cur_cap = cur_cap ? cur_cap * 2 : 16;
            cur = realloc(cur, cur_cap);
        }
        cur[cur_len++] = s[i];
        if (!set_contains(&seen, cur, cur_len)) {
            set_insert(&seen, cur, cur_len);
            vec_push(&ans, cur, cur_len);
            cur_len = 0;
        }
    }
    free(cur);
    set_free(&seen);
    return ans;
}

static i64 fold(i64 check, i64 got) {
    return (check * 131 + got) % 1000000007;
}

static i64 fold_ans(i64 check, Vec *ans) {
    i64 c = fold(check, (i64)ans->len);
    for (size_t i = 0; i < ans->len; i++) {
        c = fold(c, (i64)ans->lens[i]);
        for (size_t j = 0; j < ans->lens[i];
                j++) {
            c = fold(c,
                (i64)ans->items[i][j] - 96);
        }
    }
    return c;
}

int main(void) {
    i64 state = 3597;
    i64 check = 0;
    for (int case_num = 0; case_num < 20;
            case_num++) {
        char *s = malloc(100000);
        for (int i = 0; i < 100000; i++) {
            state = (state * 1103515245 + 12345)
                % 2147483648;
            i64 k = (state / 65536) % 26;
            s[i] = (char)(97 + k);
        }
        Vec ans = partition_string(s, 100000);
        check = fold_ans(check, &ans);
        for (size_t i = 0; i < ans.len; i++) {
            free(ans.items[i]);
        }
        free(ans.items);
        free(ans.lens);
        free(s);
    }
    printf("20 cases: checksum %lld\n", check);
    return 0;
}
