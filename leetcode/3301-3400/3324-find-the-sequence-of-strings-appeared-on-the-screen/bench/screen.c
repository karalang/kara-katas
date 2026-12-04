// LeetCode #3324 -- the bench in C, the ★ arm: one buffer of bytes; for
// each letter of the target, key 1 puts an `a` on the end, and key 2
// moves the last letter on until it is the target's; the screen is
// copied out into a fresh `malloc`ed string after every press, as the ★
// arm copies it into a fresh `String`. 3200 targets of 400 letters.
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

typedef struct {
    char **items;
    size_t len, cap;
} Seen;

static void keep(Seen *seen, const char *screen, size_t len) {
    if (seen->len == seen->cap) {
        seen->cap = seen->cap ? seen->cap * 2 : 16;
        seen->items = realloc(seen->items, seen->cap * sizeof *seen->items);
    }
    char *s = malloc(len + 1);
    memcpy(s, screen, len);
    s[len] = 0;
    seen->items[seen->len++] = s;
}

static Seen string_sequence(const char *target, size_t n) {
    char *screen = malloc(n + 1);
    size_t len = 0;
    Seen seen = {0};
    for (size_t i = 0; i < n; i++) {
        char c = target[i];
        screen[len++] = 'a';
        keep(&seen, screen, len);
        while (screen[len - 1] != c) {
            screen[len - 1] += 1;
            keep(&seen, screen, len);
        }
    }
    free(screen);
    return seen;
}

static int64_t seed = 3324;

static int64_t next_random(void) {
    seed = (seed * 1103515245 + 12345) % 2147483648LL;
    return seed / 65536;
}

int main(void) {
    // 3200 targets of 400 letters, the constraints' most, drawn at random,
    // all before any is answered; each string folded by its length and
    // last letter
    enum { TARGETS = 3200, N = 400 };
    static char targets[TARGETS][N + 1];
    const char *letters = "abcdefghijklmnopqrstuvwxyz";
    for (int t = 0; t < TARGETS; t++) {
        for (int i = 0; i < N; i++) targets[t][i] = letters[next_random() % 26];
        targets[t][N] = 0;
    }
    int64_t total = 0, check = 0;
    for (int t = 0; t < TARGETS; t++) {
        Seen seen = string_sequence(targets[t], N);
        for (size_t j = 0; j < seen.len; j++) {
            const char *s = seen.items[j];
            int64_t len = (int64_t)strlen(s);
            total += 1;
            check = (check * 31 + len * 26 + (unsigned char)s[len - 1]) % 1000000007;
            free(seen.items[j]);
        }
        free(seen.items);
    }
    printf("%d targets of 400 letters: %lld strings, checksum %lld\n", TARGETS, (long long)total,
           (long long)check);
    return 0;
}
