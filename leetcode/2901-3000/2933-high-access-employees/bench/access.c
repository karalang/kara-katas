// LeetCode #2933: High-Access Employees -- the bench's C mirror (see
// access.kara): the names grouped through a small open-addressing hash
// table, each name's minutes sorted.
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

static int64_t seed = 2933;
static int64_t next_random(void) {
    seed = (seed * 1103515245 + 12345) % 2147483648;
    return seed / 65536;
}

typedef struct {
    char name[11];
    char time[5];
} Record;

enum { SLOTS = 256, RECORDS = 100 };

typedef struct {
    const char *name;
    int64_t times[RECORDS];
    int64_t count;
} Group;

static int cmp_i64(const void *a, const void *b) {
    int64_t x = *(const int64_t *)a, y = *(const int64_t *)b;
    return (x > y) - (x < y);
}

static uint64_t hash(const char *s) {
    uint64_t h = 1469598103934665603ULL;
    for (; *s; s++) h = (h ^ (unsigned char)*s) * 1099511628211ULL;
    return h;
}

// returns the number of high-access names; their letters are added to *letters
static int64_t find_high_access_employees(const Record *log, int64_t n, int64_t *letters) {
    static Group groups[SLOTS];
    static int used[SLOTS];
    int64_t order[RECORDS], groups_used = 0;
    for (int64_t i = 0; i < n; i++) {
        uint64_t s = hash(log[i].name) % SLOTS;
        while (used[s] && strcmp(groups[s].name, log[i].name) != 0) s = (s + 1) % SLOTS;
        if (!used[s]) {
            used[s] = 1;
            groups[s].name = log[i].name;
            groups[s].count = 0;
            order[groups_used++] = (int64_t)s;
        }
        const char *t = log[i].time;
        int64_t minute = ((t[0] - '0') * 10 + (t[1] - '0')) * 60 + (t[2] - '0') * 10 + (t[3] - '0');
        groups[s].times[groups[s].count++] = minute;
    }
    int64_t high = 0;
    for (int64_t g = 0; g < groups_used; g++) {
        Group *grp = &groups[order[g]];
        qsort(grp->times, (size_t)grp->count, sizeof(int64_t), cmp_i64);
        for (int64_t i = 2; i < grp->count; i++)
            if (grp->times[i] - grp->times[i - 2] < 60) {
                high++;
                *letters += (int64_t)strlen(grp->name);
                break;
            }
        used[order[g]] = 0;
    }
    return high;
}

int main(void) {
    enum { COUNT = 20000, ROUNDS = 5 };
    Record *logs = malloc(sizeof(Record) * COUNT * RECORDS);
    for (int c = 0; c < COUNT; c++) {
        char names[10][11];
        for (int k = 0; k < 10; k++) {
            int64_t len = 1 + next_random() % 10;
            for (int64_t i = 0; i < len; i++) names[k][i] = (char)('a' + next_random() % 26);
            names[k][len] = 0;
        }
        int64_t span = c % 2 == 0 ? 1440 : 60;
        int64_t start = next_random() % (1440 - span + 1);
        for (int r = 0; r < RECORDS; r++) {
            int64_t minute = start + next_random() % span;
            Record *rec = &logs[(int64_t)c * RECORDS + r];
            strcpy(rec->name, names[next_random() % 10]);
            snprintf(rec->time, sizeof rec->time, "%02lld%02lld", (long long)(minute / 60), (long long)(minute % 60));
        }
    }
    int64_t found = 0, check = 0;
    for (int64_t round = 0; round < ROUNDS; round++)
        for (int c = 0; c < COUNT; c++) {
            int64_t letters = 0;
            found += find_high_access_employees(logs + (int64_t)c * RECORDS, RECORDS, &letters);
            check = (check * 31 + letters + round) % 1000000007;
        }
    printf("%d logs of 100, %d rounds: %lld names found, checksum %lld\n", COUNT, ROUNDS, (long long)found,
           (long long)check);
    free(logs);
    return 0;
}
