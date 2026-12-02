/* LeetCode #2570: Merge Two 2D Arrays by Summing Values -- the ★ arm's
 * two-pointer merge, benched; mirrors merge.kara. A pair is a struct of
 * two numbers, and a list an array of them with its length. */
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>

#define MOD 1000000007LL
#define LISTS 1000
#define IDS 1000

typedef struct { int64_t id, value; } Pair;
typedef struct { Pair *pairs; int64_t len; } List;

static int64_t seed = 2570;
static int64_t next_random(void) {
    seed = (seed * 1103515245 + 12345) % 2147483648LL;
    return seed / 65536;
}

/* merges a and b into out, returns the length */
static int64_t merge_arrays(const List *a, const List *b, Pair *out) {
    int64_t i = 0, j = 0, k = 0;
    while (i < a->len || j < b->len) {
        if (j == b->len || (i < a->len && a->pairs[i].id < b->pairs[j].id)) {
            out[k++] = a->pairs[i++];
        } else if (i == a->len || b->pairs[j].id < a->pairs[i].id) {
            out[k++] = b->pairs[j++];
        } else {
            out[k].id = a->pairs[i].id;
            out[k].value = a->pairs[i].value + b->pairs[j].value;
            k++; i++; j++;
        }
    }
    return k;
}

int main(void) {
    static List lists[LISTS];
    static Pair out[2 * IDS];
    for (int l = 0; l < LISTS; l++) {
        lists[l].pairs = malloc(IDS * sizeof(Pair));
        lists[l].len = 0;
        for (int64_t id = 1; id <= IDS; id++) {
            if (next_random() % 2 == 0) {
                lists[l].pairs[lists[l].len].id = id;
                lists[l].pairs[lists[l].len].value = next_random() % 1000 + 1;
                lists[l].len++;
            }
        }
    }
    int64_t check = 0;
    for (int64_t pass = 0; pass < 10; pass++) {
        for (int a = 0; a < LISTS; a++) lists[a].pairs[next_random() % lists[a].len].value += pass;
        int64_t start = check % LISTS;
        for (int64_t i = 0; i < LISTS; i++) {
            int64_t a = (start + i) % LISTS, b = (a + 1) % LISTS;
            int64_t k = merge_arrays(&lists[a], &lists[b], out);
            for (int64_t j = 0; j < k; j++) check = (check * 31 + out[j].id * 1001 + out[j].value + pass) % MOD;
        }
    }
    printf("10 passes over 1000 lists of ids to 1000: checksum %lld\n", (long long)check);
    for (int l = 0; l < LISTS; l++) free(lists[l].pairs);
    return 0;
}
