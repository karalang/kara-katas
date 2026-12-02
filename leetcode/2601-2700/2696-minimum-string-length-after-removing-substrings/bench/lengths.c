// LeetCode #2696: Minimum String Length After Removing Substrings --
// benchmark. The ★ arm's stack of the letters kept. The same workload as
// lengths.kara, lengths.rs, go-seq/main.go and lengths.py.
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

static int64_t min_length(const char *s, int64_t n, char *stack) {
    int64_t top = 0;
    for (int64_t i = 0; i < n; i++) {
        char c = s[i];
        if (top > 0 && ((stack[top - 1] == 'A' && c == 'B') || (stack[top - 1] == 'C' && c == 'D')))
            top--;
        else
            stack[top++] = c;
    }
    return top;
}

static int64_t seed = 2696;

static int64_t next_random(void) {
    seed = (seed * 1103515245 + 12345) % 2147483648LL;
    return seed / 65536;
}

static char draw(void) {
    if (next_random() % 20 < 19) return "ABCD"[next_random() % 4];
    return 'E';
}

int main(void) {
    int64_t n = 1000000;
    char *letters = malloc(n);
    char *s = malloc(n + 1);
    char *stack = malloc(n);
    for (int64_t i = 0; i < n; i++) letters[i] = draw();
    int64_t check = 0;
    for (int64_t pass = 0; pass < 50; pass++) {
        for (int i = 0; i < 1000; i++) {
            int64_t k = next_random() % n;
            letters[k] = draw();
        }
        memcpy(s, letters, n);
        s[n] = 0;
        check = (check * 1009 + min_length(s, n, stack) + pass) % 1000000007;
    }
    printf("50 passes over %lld letters: checksum %lld\n", (long long)n, (long long)check);
    free(letters);
    free(s);
    free(stack);
    return 0;
}
