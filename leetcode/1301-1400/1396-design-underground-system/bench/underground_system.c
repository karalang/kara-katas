// LeetCode #1396 bench -- C: each passenger's check-in kept in an
// open-addressed hash table by id, each route's total and count in one
// keyed by the pair of station names (FNV-1a over both); the names are
// copied in as the other languages' strings are.
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

typedef struct {
    int used;
    int id;
    char *station;
    int t;
} Inside;

typedef struct {
    int used;
    char *start, *end;
    long long total, count;
} Route;

#define INSIDE_CAP 4096
#define ROUTE_CAP 256

static Inside inside_tab[INSIDE_CAP];
static Route route_tab[ROUTE_CAP];

static uint64_t hash_int(int id) {
    uint64_t h = (uint64_t)(uint32_t)id * 0x9E3779B97F4A7C15ULL;
    return h ^ (h >> 29);
}

static uint64_t hash_pair(const char *a, const char *b) {
    uint64_t h = 1469598103934665603ULL;
    for (; *a; a++) h = (h ^ (unsigned char)*a) * 1099511628211ULL;
    h = (h ^ 0xff) * 1099511628211ULL;
    for (; *b; b++) h = (h ^ (unsigned char)*b) * 1099511628211ULL;
    return h;
}

static char *copy(const char *s) {
    size_t n = strlen(s) + 1;
    char *c = malloc(n);
    memcpy(c, s, n);
    return c;
}

static void check_in(int id, char *station_name, int t) {
    size_t i = hash_int(id) & (INSIDE_CAP - 1);
    while (inside_tab[i].used && inside_tab[i].id != id) i = (i + 1) & (INSIDE_CAP - 1);
    inside_tab[i] = (Inside){1, id, station_name, t};
}

// removal by backward shift, so no tombstones pile up
static Inside take(int id) {
    size_t i = hash_int(id) & (INSIDE_CAP - 1);
    while (inside_tab[i].id != id || !inside_tab[i].used) i = (i + 1) & (INSIDE_CAP - 1);
    Inside out = inside_tab[i];
    size_t j = i;
    for (;;) {
        j = (j + 1) & (INSIDE_CAP - 1);
        if (!inside_tab[j].used) break;
        size_t k = hash_int(inside_tab[j].id) & (INSIDE_CAP - 1);
        if ((j > i && (k <= i || k > j)) || (j < i && (k <= i && k > j))) {
            inside_tab[i] = inside_tab[j];
            i = j;
        }
    }
    inside_tab[i].used = 0;
    return out;
}

static Route *find_route(const char *a, const char *b, int create) {
    size_t i = hash_pair(a, b) & (ROUTE_CAP - 1);
    while (route_tab[i].used) {
        if (strcmp(route_tab[i].start, a) == 0 && strcmp(route_tab[i].end, b) == 0) return &route_tab[i];
        i = (i + 1) & (ROUTE_CAP - 1);
    }
    if (!create) return NULL;
    route_tab[i] = (Route){1, copy(a), copy(b), 0, 0};
    return &route_tab[i];
}

static void check_out(int id, const char *station_name, int t) {
    Inside c = take(id);
    Route *r = find_route(c.station, station_name, 1);
    r->total += t - c.t;
    r->count += 1;
    free(c.station);
}

static double get_average_time(const char *start_station, const char *end_station) {
    Route *r = find_route(start_station, end_station, 0);
    return (double)r->total / (double)r->count;
}

static long long next_random(long long *seed) {
    *seed = (*seed * 1103515245 + 12345) % 2147483648LL;
    return *seed / 65536;
}

int main(void) {
    const char *stations[8] = {"Leyton", "Paradise", "Cambridge", "Waterloo", "Bank", "Angel", "Oval", "Temple"};
    long long seed = 1396;
    long long inside[1000];
    for (int i = 0; i < 1000; i++) inside[i] = -1;
    int seen[64] = {0};
    long long routes[64];
    int nroutes = 0;
    long long t = 0, asked = 0, check = 0;
    for (int step = 0; step < 3000000; step++) {
        t += 1 + next_random(&seed) % 20;
        if (next_random(&seed) % 3 == 2 && nroutes > 0) {
            long long r = routes[next_random(&seed) % nroutes];
            double average = get_average_time(stations[r / 8], stations[r % 8]);
            check = (check * 131 + (long long)(average * 100000.0)) % 1000000007;
            asked++;
            continue;
        }
        long long rider = next_random(&seed) % 1000;
        long long s = next_random(&seed) % 8;
        if (inside[rider] >= 0) {
            check_out((int)rider, stations[s], (int)t);
            long long r = inside[rider] * 8 + s;
            if (!seen[r]) {
                seen[r] = 1;
                routes[nroutes++] = r;
            }
            inside[rider] = -1;
        } else {
            check_in((int)rider, copy(stations[s]), (int)t);
            inside[rider] = s;
        }
    }
    printf("3 * 10^6 operations: %lld averages, checksum %lld\n", asked, check);
    return 0;
}
