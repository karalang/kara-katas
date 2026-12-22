// LeetCode #1858 bench -- C: the star arm (set of words, prefixes
// looked up) on 200 rounds of 20000 prefix-chain words: 2000
// length-10 bases over a..z drawn from the LCG, all prefixes
// emitted. The set is an open-addressing hash table over
// (pointer, length) word slices, cleared per round.
#include <stdio.h>
#include <string.h>

#define TABLE_SIZE 65536
#define WORDS 20000

static char words[WORDS][11];
static int lens[WORDS];
static const char *table_ptr[TABLE_SIZE];
static int table_len[TABLE_SIZE];

static unsigned hash_slice(const char *s, int len) {
    unsigned h = 5381;
    for (int i = 0; i < len; i++) h = h * 33 + (unsigned char)s[i];
    return h & (TABLE_SIZE - 1);
}

static void set_insert(const char *s, int len) {
    unsigned at = hash_slice(s, len);
    while (table_ptr[at]) {
        if (table_len[at] == len && memcmp(table_ptr[at], s, len) == 0) return;
        at = (at + 1) & (TABLE_SIZE - 1);
    }
    table_ptr[at] = s;
    table_len[at] = len;
}

static int set_contains(const char *s, int len) {
    unsigned at = hash_slice(s, len);
    while (table_ptr[at]) {
        if (table_len[at] == len && memcmp(table_ptr[at], s, len) == 0) return 1;
        at = (at + 1) & (TABLE_SIZE - 1);
    }
    return 0;
}

int main(void) {
    long long seed = 1858;
    long long check = 0;
    for (int round = 0; round < 200; round++) {
        int n = 0;
        for (int b = 0; b < 2000; b++) {
            char base[11];
            for (int i = 0; i < 10; i++) {
                seed = (seed * 1103515245 + 12345) % 2147483648;
                base[i] = (char)('a' + (seed / 65536) % 26);
            }
            base[10] = '\0';
            for (int i = 1; i <= 10; i++) {
                memcpy(words[n], base, i);
                words[n][i] = '\0';
                lens[n] = i;
                n++;
            }
        }
        memset(table_ptr, 0, sizeof table_ptr);
        for (int i = 0; i < n; i++) set_insert(words[i], lens[i]);
        const char *best = "";
        int best_len = 0;
        for (int i = 0; i < n; i++) {
            int ok = 1;
            for (int p = 1; p <= lens[i]; p++) {
                if (!set_contains(words[i], p)) { ok = 0; break; }
            }
            if (ok && (lens[i] > best_len ||
                       (lens[i] == best_len && strcmp(words[i], best) < 0))) {
                best = words[i];
                best_len = lens[i];
            }
        }
        check = (check * 131 + best_len + 1) % 1000000007;
        for (int i = 0; i < best_len; i++) {
            check = (check * 131 + (unsigned char)best[i]) % 1000000007;
        }
    }
    printf("200 rounds of 20000 words: checksum %lld\n", check);
    return 0;
}
