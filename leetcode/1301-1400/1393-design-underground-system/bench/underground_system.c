// LeetCode #1393 bench -- C: the star arm: open trips in an
// open-addressing hash table by id, completed route totals in
// another by (from, to) pair. O(1) per op.

#include <stdint.h>
#include <stdio.h>
#include <string.h>

// At most 10000 ids are ever open (one at a time in this harness,
// since each trip checks out before the next checks in) and at most
// 100 * 100 routes exist, so fixed tables with linear probing do.
#define OPEN_SLOTS 32768
#define ROUTE_SLOTS 32768

typedef struct {
    int64_t key;     // id, or from * 128 + to for routes
    int64_t a;       // open: station; routes: total time
    int64_t b;       // open: start time; routes: trip count
    unsigned char used;
} Slot;

static Slot open_table[OPEN_SLOTS];
static Slot route_table[ROUTE_SLOTS];

static Slot *find_slot(Slot *table, int64_t slots, int64_t key) {
    unsigned h = (unsigned)((uint64_t)key * 2654435761u) & (unsigned)(slots - 1);
    while (table[h].used && table[h].key != key) h = (h + 1) & (unsigned)(slots - 1);
    return &table[h];
}

static void check_in(int64_t id, int64_t station, int64_t t) {
    Slot *s = find_slot(open_table, OPEN_SLOTS, id);
    s->used = 1;
    s->key = id;
    s->a = station;
    s->b = t;
}

static void check_out(int64_t id, int64_t station, int64_t t) {
    Slot *s = find_slot(open_table, OPEN_SLOTS, id);
    int64_t from = s->a, start = s->b;
    // Delete by clearing and rehashing the probe run that follows,
    // so later lookups still find their keys.
    s->used = 0;
    unsigned h = (unsigned)(s - open_table);
    for (unsigned i = (h + 1) & (OPEN_SLOTS - 1); open_table[i].used;
         i = (i + 1) & (OPEN_SLOTS - 1)) {
        Slot moved = open_table[i];
        open_table[i].used = 0;
        Slot *dst = find_slot(open_table, OPEN_SLOTS, moved.key);
        *dst = moved;
    }
    Slot *r = find_slot(route_table, ROUTE_SLOTS, from * 128 + station);
    if (!r->used) {
        r->used = 1;
        r->key = from * 128 + station;
        r->a = 0;
        r->b = 0;
    }
    r->a += t - start;
    r->b += 1;
}

static double get_average_time(int64_t from, int64_t to) {
    Slot *r = find_slot(route_table, ROUTE_SLOTS, from * 128 + to);
    return (double)r->a / (double)r->b;
}

static int64_t next_random(int64_t *seed) {
    *seed = (*seed * 1103515245 + 12345) % 2147483648LL;
    return *seed / 65536;
}

int main(void) {
    int64_t seed = 1393;
    int64_t check = 0;
    for (int w = 0; w < 20; w++) {
        memset(open_table, 0, sizeof open_table);
        memset(route_table, 0, sizeof route_table);
        int64_t t = 0;
        for (int i = 0; i < 100000; i++) {
            int64_t id = i % 10000;
            int64_t from = next_random(&seed) % 100 + 1;
            int64_t to = next_random(&seed) % 100 + 1;
            t += next_random(&seed) % 5 + 1;
            check_in(id, from, t);
            t += next_random(&seed) % 20 + 1;
            check_out(id, to, t);
            if (i % 100 == 99) {
                check = (check * 131 +
                         (int64_t)(get_average_time(from, to) * 1000.0 + 0.5)) %
                        1000000007LL;
            }
        }
    }
    printf("1393 bench checksum %lld\n", (long long)check);
    return 0;
}
