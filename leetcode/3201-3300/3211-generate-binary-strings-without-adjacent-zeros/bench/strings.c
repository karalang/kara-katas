// Mirror of strings.kara (the ★ arm) and its bench.
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

// a growable list of strings, each kept in its own allocation like the
// Kara arm's Vec[String]
typedef struct {
    char **items;
    int64_t len, cap;
} List;

static void push(List *list, const char *prefix, int64_t n) {
    if (list->len == list->cap) {
        list->cap = list->cap ? list->cap * 2 : 4;
        list->items = realloc(list->items, list->cap * sizeof(char *));
    }
    char *copy = malloc(n + 1);
    memcpy(copy, prefix, n + 1);
    list->items[list->len++] = copy;
}

static void extend(int64_t n, char *prefix, int64_t len, List *found) {
    if (len == n) {
        push(found, prefix, n);
        return;
    }
    if (!(len > 0 && prefix[len - 1] == '0')) {
        prefix[len] = '0';
        prefix[len + 1] = 0;
        extend(n, prefix, len + 1, found);
        prefix[len] = 0;
    }
    prefix[len] = '1';
    prefix[len + 1] = 0;
    extend(n, prefix, len + 1, found);
    prefix[len] = 0;
}

int main(void) {
    int64_t total = 0, check = 0;
    char prefix[20] = {0};
    for (int r = 0; r < 1200; r++) {
        List strings = {0};
        extend(18, prefix, 0, &strings);
        int at = r % 18;
        int64_t letters = 0;
        for (int64_t i = 0; i < strings.len; i++) letters += (unsigned char)strings.items[i][at];
        total += strings.len;
        check = (check * 31 + letters) % 1000000007;
        for (int64_t i = 0; i < strings.len; i++) free(strings.items[i]);
        free(strings.items);
    }
    printf("n = 18, 1200 rounds: string sum %lld, checksum %lld\n", (long long)total, (long long)check);
    return 0;
}
