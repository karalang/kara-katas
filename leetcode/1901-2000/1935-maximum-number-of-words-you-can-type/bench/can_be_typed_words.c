// bench: LeetCode #1935 Maximum Number of Words You Can Type, the ★ arm in
// C: the broken letters in a 256-entry table standing in for the set, and
// the words walked between spaces. The same workload as
// can_be_typed_words.kara.
#include <stdint.h>
#include <stdio.h>
#include <string.h>

static int64_t can_be_typed_words(const char *text, const char *broken_letters) {
    char broken[256] = {0};
    for (const char *p = broken_letters; *p; p++) broken[(unsigned char)*p] = 1;
    int64_t count = 0;
    const char *p = text;
    for (;;) {
        int hit = 0;
        while (*p && *p != ' ') {
            if (broken[(unsigned char)*p]) hit = 1;
            p++;
        }
        if (!hit) count++;
        if (!*p) break;
        p++;
    }
    return count;
}

static int64_t seed = 1935;

static int64_t next_random(void) {
    seed = (seed * 1103515245 + 12345) % 2147483648;
    return seed / 65536;
}

static void random_text(char *out, int64_t most, int64_t longest, int64_t m) {
    int64_t len = 0;
    for (;;) {
        int64_t room = len == 0 ? most : most - len - 1;
        if (room < 1) break;
        int64_t n = 1 + next_random() % longest;
        if (n > room) n = room;
        if (len > 0) out[len++] = ' ';
        for (int64_t i = 0; i < n; i++) out[len++] = (char)('a' + next_random() % m);
    }
    out[len] = 0;
}

static void random_broken(char *out, int64_t k) {
    char letters[26];
    for (int i = 0; i < 26; i++) letters[i] = (char)('a' + i);
    for (int64_t i = 25; i >= 1; i--) {
        int64_t j = next_random() % (i + 1);
        char x = letters[i];
        letters[i] = letters[j];
        letters[j] = x;
    }
    memcpy(out, letters, k);
    out[k] = 0;
}

static char texts[10][10001];

int main(void) {
    for (int i = 0; i < 10; i++) random_text(texts[i], 10000, 7, 26);
    int64_t check = 0;
    char broken[27];
    for (int call = 0; call < 5000; call++) {
        random_broken(broken, check % 9);
        check = (check * 31 + can_be_typed_words(texts[check % 10], broken) + 1) % 1000000007;
    }
    printf("5000 calls: checksum %lld\n", (long long)check);
    return 0;
}
