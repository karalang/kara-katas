// LeetCode #1772 bench -- C: the star arm on 10 rounds of 50000
// responses of 6 words over 1000 features; words are noise 1 time
// in 10, else a feature skewed toward low indices (t*t/1000), all
// from the LCG. Counts and last-seen response live in an
// open-addressing hash table keyed on the feature name (word slices
// are hashed in place); responses are built in one arena; indices
// are qsort'ed by (count desc, index asc), the explicit tiebreak
// qsort's instability needs.
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

#define FEATURES 1000
#define RESPONSES 50000
#define WORDS 6
#define TABLE_SIZE 4096

static char feature_names[FEATURES][5];
static const char *noise[5] = {"the", "like", "wow", "very", "cool"};

typedef struct {
    const char *key;
    int len;
    int count;
    int last_seen;
    int index;
} Entry;

static Entry table[TABLE_SIZE];
static int order[FEATURES];

static unsigned hash_slice(const char *s, int len) {
    unsigned h = 2166136261u;
    for (int i = 0; i < len; i++) {
        h ^= (unsigned char)s[i];
        h *= 16777619u;
    }
    return h;
}

static Entry *lookup(const char *s, int len) {
    unsigned at = hash_slice(s, len) & (TABLE_SIZE - 1);
    while (table[at].key) {
        if (table[at].len == len && memcmp(table[at].key, s, len) == 0) {
            return &table[at];
        }
        at = (at + 1) & (TABLE_SIZE - 1);
    }
    return NULL;
}

static int by_count(const void *pa, const void *pb) {
    int a = *(const int *)pa;
    int b = *(const int *)pb;
    Entry *ea = lookup(feature_names[a], 4);
    Entry *eb = lookup(feature_names[b], 4);
    if (ea->count != eb->count) return eb->count - ea->count;
    return a - b;
}

int main(void) {
    for (int i = 0; i < FEATURES; i++) {
        feature_names[i][0] = 'f';
        feature_names[i][1] = (char)('a' + i / 676);
        feature_names[i][2] = (char)('a' + (i / 26) % 26);
        feature_names[i][3] = (char)('a' + i % 26);
        feature_names[i][4] = '\0';
    }
    /* Each response: 6 words of at most 4 letters + 5 spaces + NUL. */
    char *arena = malloc((size_t)RESPONSES * 32);
    char **responses = malloc(sizeof(char *) * RESPONSES);
    if (!arena || !responses) return 1;
    long long seed = 1772;
    long long check = 0;
    for (int round = 0; round < 10; round++) {
        char *cursor = arena;
        for (int r = 0; r < RESPONSES; r++) {
            responses[r] = cursor;
            for (int j = 0; j < WORDS; j++) {
                if (j > 0) *cursor++ = ' ';
                seed = (seed * 1103515245 + 12345) % 2147483648LL;
                long long d = seed / 65536;
                const char *word;
                if (d % 10 == 0) {
                    word = noise[(d / 10) % 5];
                } else {
                    long long t = (d / 10) % 1000;
                    word = feature_names[t * t / 1000];
                }
                int len = (int)strlen(word);
                memcpy(cursor, word, len);
                cursor += len;
            }
            *cursor++ = '\0';
        }
        memset(table, 0, sizeof table);
        for (int i = 0; i < FEATURES; i++) {
            unsigned at = hash_slice(feature_names[i], 4) & (TABLE_SIZE - 1);
            while (table[at].key) at = (at + 1) & (TABLE_SIZE - 1);
            table[at].key = feature_names[i];
            table[at].len = 4;
            table[at].count = 0;
            table[at].last_seen = -1;
            table[at].index = i;
        }
        for (int r = 0; r < RESPONSES; r++) {
            const char *s = responses[r];
            while (*s) {
                const char *start = s;
                while (*s && *s != ' ') s++;
                Entry *e = lookup(start, (int)(s - start));
                if (e && e->last_seen != r) {
                    e->last_seen = r;
                    e->count++;
                }
                if (*s == ' ') s++;
            }
        }
        for (int i = 0; i < FEATURES; i++) order[i] = i;
        qsort(order, FEATURES, sizeof(int), by_count);
        check = (check * 131 + FEATURES + 2) % 1000000007LL;
        for (int i = 0; i < FEATURES; i++) {
            check = (check * 131 + order[i] + 2) % 1000000007LL;
        }
    }
    printf("10 rounds of 50000 responses, 1000 features: checksum %lld\n", check);
    free(arena);
    free(responses);
    return 0;
}
