// LeetCode #3508 bench -- C: the star arm's
// mechanism hand-rolled on one router of limit
// 10000 driven through 1000000 calls generated
// from the LCG (seed 3508), four draws per call:
// the kind is add 6/10, forward 2/10, get_count
// 2/10; the timestamp clock starts at 1 and
// advances by 0..2 on every call, so add
// timestamps are non-decreasing; an add names a
// source in 1..1000 and a destination in 1..64,
// and a get_count names a destination in 1..64
// and the window ending at the clock, starting
// 0..4999 ticks earlier (clamped to 1). Every
// result folds into the checksum by (check * 131
// + got % 1000000007) % 1000000007, tagged by
// kind: an add folds 11 for true and 10 for
// false; a forward folds 20 when empty,
// otherwise 21 then source, destination and
// timestamp; a get_count folds 30 then the
// count. Generation is inside the timed region
// for every implementation. The FIFO is a ring
// of limit slots, the triple set is an
// open-addressing hash table keyed by the triple
// packed into 64 bits (the bench bounds -- source
// <= 1000, destination <= 64, timestamp well
// under 2^32 -- make the packing exact; it is
// rebuilt from the ring when tombstones pile
// up), and each destination 1..64 owns a
// growable timestamp array with a head index,
// searched by binary search -- the same three
// structures as the star arm, with the
// destination map a direct array because the
// bench destination pool is 64 wide.

#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

typedef long long i64;

#define LIMIT 10000
#define TABLE_SIZE 32768
#define TOMBSTONE UINT64_MAX

static i64 ring_source[LIMIT];
static i64 ring_dest[LIMIT];
static i64 ring_time[LIMIT];
static i64 ring_head;
static i64 ring_size;

static uint64_t table[TABLE_SIZE];
static i64 table_used; /* live entries + tombstones */

typedef struct {
    i64 *times;
    i64 len;
    i64 cap;
    i64 head;
} DestTimes;

static DestTimes by_dest[65];

static uint64_t pack(i64 source, i64 dest, i64 time) {
    return ((uint64_t)time << 32)
        | ((uint64_t)source << 16) | (uint64_t)dest;
}

static uint64_t hash64(uint64_t x) {
    x ^= x >> 33;
    x *= 0xff51afd7ed558ccdULL;
    x ^= x >> 33;
    return x;
}

static int set_contains(uint64_t key) {
    uint64_t i = hash64(key) & (TABLE_SIZE - 1);
    while (table[i] != 0) {
        if (table[i] == key) {
            return 1;
        }
        i = (i + 1) & (TABLE_SIZE - 1);
    }
    return 0;
}

static void set_insert(uint64_t key) {
    uint64_t i = hash64(key) & (TABLE_SIZE - 1);
    while (table[i] != 0 && table[i] != TOMBSTONE) {
        i = (i + 1) & (TABLE_SIZE - 1);
    }
    if (table[i] == 0) {
        table_used++;
    }
    table[i] = key;
}

static void set_remove(uint64_t key) {
    uint64_t i = hash64(key) & (TABLE_SIZE - 1);
    while (table[i] != key) {
        i = (i + 1) & (TABLE_SIZE - 1);
    }
    table[i] = TOMBSTONE;
}

/* rebuild the set from the live ring once
   tombstones make probes long */
static void set_maybe_rebuild(void) {
    if (table_used < TABLE_SIZE * 7 / 10) {
        return;
    }
    memset(table, 0, sizeof table);
    table_used = 0;
    for (i64 i = 0; i < ring_size; i++) {
        i64 slot = (ring_head + i) % LIMIT;
        set_insert(pack(ring_source[slot],
                        ring_dest[slot],
                        ring_time[slot]));
    }
}

static void drop_oldest(i64 *source, i64 *dest,
                        i64 *time) {
    *source = ring_source[ring_head];
    *dest = ring_dest[ring_head];
    *time = ring_time[ring_head];
    ring_head = (ring_head + 1) % LIMIT;
    ring_size--;
    set_remove(pack(*source, *dest, *time));
    DestTimes *entry = &by_dest[*dest];
    entry->head++;
    if (entry->head >= 1024
        && entry->head * 2 >= entry->len) {
        entry->len -= entry->head;
        memmove(entry->times,
                entry->times + entry->head,
                (size_t)entry->len * sizeof(i64));
        entry->head = 0;
    }
    set_maybe_rebuild();
}

static int add_packet(i64 source, i64 dest, i64 time) {
    uint64_t key = pack(source, dest, time);
    if (set_contains(key)) {
        return 0;
    }
    if (ring_size >= LIMIT) {
        i64 s, d, t;
        drop_oldest(&s, &d, &t);
    }
    i64 slot = (ring_head + ring_size) % LIMIT;
    ring_source[slot] = source;
    ring_dest[slot] = dest;
    ring_time[slot] = time;
    ring_size++;
    set_insert(key);
    DestTimes *entry = &by_dest[dest];
    if (entry->len == entry->cap) {
        entry->cap = entry->cap ? entry->cap * 2 : 64;
        entry->times = realloc(
            entry->times,
            (size_t)entry->cap * sizeof(i64));
    }
    entry->times[entry->len++] = time;
    return 1;
}

/* first index in times[0..len) with value >= x
   (or > x when strict), the partition_point */
static i64 bound(const i64 *times, i64 len, i64 x,
                 int strict) {
    i64 lo = 0;
    i64 hi = len;
    while (lo < hi) {
        i64 mid = lo + (hi - lo) / 2;
        if (times[mid] < x
            || (strict && times[mid] == x)) {
            lo = mid + 1;
        } else {
            hi = mid;
        }
    }
    return lo;
}

static i64 get_count(i64 dest, i64 start, i64 end) {
    DestTimes *entry = &by_dest[dest];
    i64 lo = bound(entry->times, entry->len, start, 0);
    if (lo < entry->head) {
        lo = entry->head;
    }
    i64 hi = bound(entry->times, entry->len, end, 1);
    return hi <= lo ? 0 : hi - lo;
}

static i64 next_random(i64 *seed) {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    return *seed / 65536;
}

static i64 fold_check(i64 check, i64 got) {
    return (check * 131 + got % 1000000007) % 1000000007;
}

int main(void) {
    i64 seed = 3508;
    i64 check = 0;
    i64 clock = 1;
    for (int i = 0; i < 1000000; i++) {
        i64 rk = next_random(&seed);
        i64 ra = next_random(&seed);
        i64 rb = next_random(&seed);
        i64 rc = next_random(&seed);
        clock += rc % 3;
        if (rk % 10 < 6) {
            int ok = add_packet(1 + ra % 1000,
                                1 + rb % 64, clock);
            check = fold_check(check, ok ? 11 : 10);
        } else if (rk % 10 < 8) {
            if (ring_size == 0) {
                check = fold_check(check, 20);
            } else {
                i64 s, d, t;
                drop_oldest(&s, &d, &t);
                check = fold_check(check, 21);
                check = fold_check(check, s);
                check = fold_check(check, d);
                check = fold_check(check, t);
            }
        } else {
            i64 start = clock - ra % 5000;
            if (start < 1) {
                start = 1;
            }
            check = fold_check(check, 30);
            check = fold_check(
                check, get_count(1 + rb % 64, start,
                                 clock));
        }
    }
    printf("1000000 ops: checksum %lld\n", check);
    return 0;
}
