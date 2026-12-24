// LeetCode #3527 bench -- C: the star arm
// (a hash set per day deduplicating, a
// hash map counting days per word) on 20
// surveys of 1000 days x 100 responses,
// words drawn from a 32-word pool by the
// LCG (seed 3527). Generation is inside
// the timed region. The checksum folds in
// each survey's answer characters, then
// its length. C has no hash table in the
// standard library, so both tables are
// the small open-addressing table below
// (FNV-1a, linear probing); the pool
// bounds distinct words at 32, far under
// the table size, so no growth is needed.
#include <stdio.h>
#include <string.h>

#define DAYS 1000
#define ENTRIES 100
#define TABLE_SIZE 1024

static const char *pool[32] = {
    "bad", "good", "great", "notsure",
    "ok", "fine", "poor", "meh",
    "awesome", "awful", "decent",
    "superb", "terrible", "average",
    "lovely", "dreadful", "pleasant",
    "horrible", "nice", "nasty",
    "happy", "sad", "glad", "sorry",
    "perfect", "broken", "smooth",
    "rough", "bright", "gloomy",
    "calm", "wild",
};

static const char *responses[DAYS][ENTRIES];

typedef struct {
    const char *key;
    long long value;
} Entry;

static Entry counts[TABLE_SIZE];
static Entry seen[TABLE_SIZE];

static unsigned long hash_word(const char *word) {
    unsigned long hash = 1469598103934665603UL;
    for (const unsigned char *p =
             (const unsigned char *)word;
         *p; p++) {
        hash ^= *p;
        hash *= 1099511628211UL;
    }
    return hash;
}

// The slot for word in table: its entry
// if present, else the first empty slot
// on its probe chain.
static Entry *slot_for(Entry *table,
                       const char *word) {
    unsigned long i =
        hash_word(word) % TABLE_SIZE;
    while (table[i].key != NULL
           && strcmp(table[i].key, word) != 0)
        i = (i + 1) % TABLE_SIZE;
    return &table[i];
}

static void clear_table(Entry *table) {
    for (int i = 0; i < TABLE_SIZE; i++) {
        table[i].key = NULL;
        table[i].value = 0;
    }
}

static const char *find_common_response(void) {
    clear_table(counts);
    for (int day = 0; day < DAYS; day++) {
        clear_table(seen);
        for (int entry = 0; entry < ENTRIES;
             entry++) {
            const char *word =
                responses[day][entry];
            Entry *slot = slot_for(seen, word);
            if (slot->key == NULL) {
                slot->key = word;
                Entry *count =
                    slot_for(counts, word);
                count->key = word;
                count->value += 1;
            }
        }
    }
    const char *best = "";
    long long best_count = 0;
    for (int i = 0; i < TABLE_SIZE; i++) {
        if (counts[i].key == NULL)
            continue;
        if (counts[i].value > best_count
            || (counts[i].value == best_count
                && strcmp(counts[i].key, best)
                       < 0)) {
            best = counts[i].key;
            best_count = counts[i].value;
        }
    }
    return best;
}

static long long next_random(long long *seed) {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    return *seed / 65536;
}

static long long fold_answer(long long check,
                             const char *answer) {
    long long folded = check;
    for (const unsigned char *p =
             (const unsigned char *)answer;
         *p; p++)
        folded = (folded * 131 + *p) % 1000000007;
    return (folded * 131
            + (long long)strlen(answer))
           % 1000000007;
}

int main(void) {
    long long seed = 3527;
    long long check = 0;
    for (int survey = 0; survey < 20; survey++) {
        for (int day = 0; day < DAYS; day++)
            for (int entry = 0; entry < ENTRIES;
                 entry++)
                responses[day][entry] =
                    pool[next_random(&seed) % 32];
        check = fold_answer(
            check, find_common_response());
    }
    printf("20 surveys: checksum %lld\n", check);
    return 0;
}
