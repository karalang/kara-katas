// LeetCode #2589: Minimum Time to Complete All Tasks -- the ★ arm in C,
// benched: the same greedy (qsort by end into a copy) over a char array
// of on seconds, and the same workload as tasks.kara.

#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

#define TASKS 2000
#define LISTS 4

typedef struct { int64_t start, end, duration; } task;

static int by_end(const void *a, const void *b) {
    int64_t x = ((const task *)a)->end, y = ((const task *)b)->end;
    return (x > y) - (x < y);
}

static task order[TASKS];
static char on[2001];

static int64_t find_minimum_time(const task *tasks, int64_t n) {
    memcpy(order, tasks, n * sizeof(task));
    qsort(order, n, sizeof(task), by_end);
    int64_t last = order[n - 1].end;
    memset(on, 0, last + 1);
    int64_t total = 0;
    for (int64_t k = 0; k < n; k++) {
        int64_t need = order[k].duration;
        for (int64_t t = order[k].start; t <= order[k].end; t++)
            if (on[t]) need--;
        for (int64_t t = order[k].end; need > 0; t--) {
            if (!on[t]) {
                on[t] = 1;
                need--;
                total++;
            }
        }
    }
    return total;
}

static int64_t seed = 2589;

static int64_t next_random(void) {
    seed = (seed * 1103515245 + 12345) % 2147483648;
    return seed / 65536;
}

static task random_task(void) {
    task t;
    t.end = next_random() % 2000 + 1;
    t.start = next_random() % t.end + 1;
    t.duration = next_random() % (t.end - t.start + 1) + 1;
    return t;
}

static task lists[LISTS][TASKS];

int main(void) {
    for (int l = 0; l < LISTS; l++)
        for (int i = 0; i < TASKS; i++) lists[l][i] = random_task();
    int64_t check = 0;
    for (int64_t pass = 0; pass < 60; pass++) {
        for (int l = 0; l < LISTS; l++) {
            int64_t at = next_random() % TASKS;
            lists[l][at] = random_task();
        }
        int64_t start = check % LISTS;
        for (int i = 0; i < LISTS; i++)
            check = (check * 31 + find_minimum_time(lists[(start + i) % LISTS], TASKS) + pass) % 1000000007;
    }
    printf("60 passes over 4 lists of 2000 tasks: checksum %lld\n", (long long)check);
    return 0;
}
