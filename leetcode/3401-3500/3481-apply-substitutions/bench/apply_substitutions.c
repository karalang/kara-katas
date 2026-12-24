// LeetCode #3481 bench -- C: the star arm (memoised
// depth-first expansion; the cache is a flat array
// indexed by key letter where the other mirrors use
// a map) on 5000 copies of the doubling chain: ten
// keys A..J with A = "ab" and each later value
// "%prev%%prev%", text every key's placeholder joined
// by '_', so each result is 2055 chars (segment
// lengths 2, 4, ..., 1024 plus 9 separators). The
// replacements and text are rebuilt inside the timed
// region for every case; the checksum folds in each
// result's length and then each byte.
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

static char raw[10][16];
static char *cache[10];
static char text_buf[64];

static char *expand_key(int idx) {
    if (cache[idx]) return cache[idx];
    const char *value = raw[idx];
    size_t cap = 4096, len = 0;
    char *out = malloc(cap);
    for (size_t i = 0; value[i]; ) {
        if (value[i] == '%') {
            const char *sub = expand_key(value[i + 1] - 'A');
            size_t sub_len = strlen(sub);
            memcpy(out + len, sub, sub_len);
            len += sub_len;
            i += 3;
        } else {
            out[len++] = value[i++];
        }
    }
    out[len] = '\0';
    cache[idx] = out;
    return out;
}

static char *apply_substitutions(void) {
    size_t cap = 4096, len = 0;
    char *out = malloc(cap);
    for (size_t i = 0; text_buf[i]; ) {
        if (text_buf[i] == '%') {
            const char *sub = expand_key(text_buf[i + 1] - 'A');
            size_t sub_len = strlen(sub);
            memcpy(out + len, sub, sub_len);
            len += sub_len;
            i += 3;
        } else {
            out[len++] = text_buf[i++];
        }
    }
    out[len] = '\0';
    return out;
}

static void build_case(void) {
    strcpy(raw[0], "ab");
    for (int i = 1; i < 10; i++)
        sprintf(raw[i], "%%%c%%%%%c%%", 'A' + i - 1, 'A' + i - 1);
    text_buf[0] = '\0';
    for (int i = 0; i < 10; i++) {
        char part[8];
        sprintf(part, "%s%%%c%%", i ? "_" : "", 'A' + i);
        strcat(text_buf, part);
    }
    for (int i = 0; i < 10; i++) cache[i] = NULL;
}

int main(void) {
    long long check = 0;
    for (int c = 0; c < 5000; c++) {
        build_case();
        char *got = apply_substitutions();
        size_t len = strlen(got);
        check = (check * 131 + (long long)len) % 1000000007;
        for (size_t i = 0; i < len; i++)
            check = (check * 131 + (unsigned char)got[i]) % 1000000007;
        free(got);
        for (int i = 0; i < 10; i++) free(cache[i]);
    }
    printf("5000 cases: checksum %lld\n", check);
    return 0;
}
