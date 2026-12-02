// Mirror of better.kara's bench (the ★ arm).
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

static int64_t seed = 3167;

static int64_t next_random(void) {
    seed = (seed * 1103515245 + 12345) % 2147483648LL;
    return seed / 65536;
}

// writes the better compression into out (room for 26 * 21 bytes) and
// returns its length
static int64_t better_compression(const char *compressed, int64_t n, char *out) {
    int64_t tally[26] = {0};
    int64_t letter = 0;
    int64_t count = 0;
    for (int64_t i = 0; i < n; i++) {
        char b = compressed[i];
        if (b >= 'a' && b <= 'z') {
            tally[letter] += count;
            letter = b - 'a';
            count = 0;
        } else {
            count = count * 10 + (b - '0');
        }
    }
    tally[letter] += count;
    int64_t len = 0;
    for (int i = 0; i < 26; i++) {
        if (tally[i] > 0) {
            len += sprintf(out + len, "%c%lld", 'a' + i, (long long)tally[i]);
        }
    }
    return len;
}

int main(void) {
    static char texts[40][60001];
    int64_t lengths[40];
    for (int t = 0; t < 40; t++) {
        int64_t letters = 1 + (t * 7) % 26;
        int64_t size = 0;
        for (;;) {
            char letter = (char)('a' + next_random() % letters);
            int64_t count = 1 + next_random() % 10000;
            char piece[32];
            int len = sprintf(piece, "%c%lld", letter, (long long)count);
            if (size + len > 60000) break;
            memcpy(texts[t] + size, piece, len);
            size += len;
        }
        texts[t][size] = 0;
        lengths[t] = size;
    }
    char out[26 * 21 + 1];
    int64_t total = 0, check = 0;
    for (int r = 0; r < 20; r++) {
        for (int t = 0; t < 40; t++) {
            int64_t len = better_compression(texts[t], lengths[t], out);
            total += len;
            for (int64_t i = 0; i < len; i++) {
                check = (check * 31 + (unsigned char)out[i]) % 1000000007;
            }
        }
    }
    printf("40 texts of 60000 characters, 20 rounds: %lld characters, checksum %lld\n",
           (long long)total, (long long)check);
    return 0;
}
