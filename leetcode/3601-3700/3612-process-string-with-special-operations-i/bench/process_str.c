/*
 * Bench for LeetCode #3612: the
 * star arm on 1000 strings
 * generated in the loop from the
 * LCG seeded 3612 -- state = (state
 * * 1103515245 + 12345) %
 * 2147483648, draw = state / 65536
 * -- continuing across cases. Each
 * string is 4 + draw % 3 lowercase
 * letters (each letter a draw
 * modulo 26), then fourteen '#'
 * operations with a '%' interleaved
 * after the fifth and tenth '#',
 * for a length of 20..22. The
 * fourteen doublings grow the 4..6
 * starting letters to a result of
 * 65536..98304 characters, and the
 * two reversals exercise the star
 * arm's lazy flag at large sizes:
 * '#' materializes the logical
 * order and duplicates it, '%'
 * itself is O(1). Generation is
 * inside the timed region for every
 * implementation. The sink folds
 * each result's length and the
 * character codes at positions 0,
 * len/4, len/2, 3*len/4 and len-1,
 * each as check = (check * 131 +
 * value) % 1000000007, and prints
 * "1000 cases: checksum N".
 */

#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>

typedef int64_t i64;

/* A circular-buffer deque of chars:
 * buf[head .. head+len) modulo cap
 * is the physical order. */
typedef struct {
    char *buf;
    i64 cap;
    i64 head;
    i64 len;
} Deque;

static void dq_grow(Deque *d) {
    i64 ncap = d->cap > 0 ? d->cap * 2 : 16;
    char *nbuf = malloc((size_t)ncap);
    for (i64 i = 0; i < d->len; i++) {
        nbuf[i] = d->buf[
            (d->head + i) % d->cap];
    }
    free(d->buf);
    d->buf = nbuf;
    d->cap = ncap;
    d->head = 0;
}

static void dq_push_back(Deque *d, char c) {
    if (d->len == d->cap) {
        dq_grow(d);
    }
    d->buf[(d->head + d->len) % d->cap] = c;
    d->len += 1;
}

static void dq_push_front(Deque *d, char c) {
    if (d->len == d->cap) {
        dq_grow(d);
    }
    d->head = (d->head - 1 + d->cap)
        % d->cap;
    d->buf[d->head] = c;
    d->len += 1;
}

static void dq_pop_back(Deque *d) {
    if (d->len > 0) {
        d->len -= 1;
    }
}

static void dq_pop_front(Deque *d) {
    if (d->len > 0) {
        d->head = (d->head + 1) % d->cap;
        d->len -= 1;
    }
}

/* Materialize for '#': rebuild the
 * deque in logical order (reversed
 * while the flag is set) duplicated,
 * head at 0, flag cleared by the
 * caller. */
static void dq_duplicate(Deque *d, int rev) {
    i64 n = d->len;
    i64 ncap = n > 0 ? 2 * n : 16;
    char *nbuf = malloc((size_t)ncap);
    for (i64 i = 0; i < n; i++) {
        i64 idx = rev ? n - 1 - i : i;
        nbuf[i] = d->buf[
            (d->head + idx) % d->cap];
    }
    memcpy(nbuf + n, nbuf, (size_t)n);
    free(d->buf);
    d->buf = nbuf;
    d->cap = ncap;
    d->head = 0;
    d->len = 2 * n;
}

static char *process_str(const char *s,
        i64 *out_len) {
    Deque d = {NULL, 0, 0, 0};
    int rev = 0;
    for (const char *p = s; *p; p++) {
        char c = *p;
        if (c == '*') {
            if (rev) {
                dq_pop_front(&d);
            } else {
                dq_pop_back(&d);
            }
        } else if (c == '#') {
            dq_duplicate(&d, rev);
            rev = 0;
        } else if (c == '%') {
            rev = !rev;
        } else if (rev) {
            dq_push_front(&d, c);
        } else {
            dq_push_back(&d, c);
        }
    }
    char *out = malloc(
        (size_t)(d.len + 1));
    for (i64 i = 0; i < d.len; i++) {
        i64 idx = rev ? d.len - 1 - i : i;
        out[i] = d.buf[
            (d.head + idx) % d.cap];
    }
    out[d.len] = '\0';
    *out_len = d.len;
    free(d.buf);
    return out;
}

static i64 next_random(i64 *state) {
    *state = (*state * 1103515245 + 12345)
        % 2147483648;
    return *state / 65536;
}

static i64 fold(i64 check, i64 val) {
    return (check * 131 + val)
        % 1000000007;
}

int main(void) {
    i64 state = 3612;
    i64 check = 0;
    for (i64 t = 0; t < 1000; t++) {
        i64 letters = 4
            + next_random(&state) % 3;
        char s[32];
        i64 m = 0;
        for (i64 i = 0; i < letters; i++) {
            s[m++] = (char)('a'
                + next_random(&state) % 26);
        }
        for (i64 k = 1; k < 15; k++) {
            s[m++] = '#';
            if (k == 5 || k == 10) {
                s[m++] = '%';
            }
        }
        s[m] = '\0';
        i64 n = 0;
        char *ans = process_str(s, &n);
        check = fold(check, n);
        i64 positions[5] = {0, n / 4,
            n / 2, 3 * n / 4, n - 1};
        for (int i = 0; i < 5; i++) {
            check = fold(check,
                (unsigned char)
                    ans[positions[i]]);
        }
        free(ans);
    }
    printf("1000 cases: checksum %lld\n",
        (long long)check);
    return 0;
}
