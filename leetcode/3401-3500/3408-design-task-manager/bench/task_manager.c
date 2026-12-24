// LeetCode #3408 bench -- C: the star arm (truth in a
// hash map, lazy binary heap of (priority, taskId)
// entries ordered largest first) on 20 random cases
// from the LCG: 1..16384 initial tasks each (taskIds
// 0..n-1, users 0..999, priorities 0..999999), then n
// further calls -- edit (3/10) and rmv (2/10) naming
// an initial taskId, which may already be gone, add
// (2/10) of a fresh taskId, and exec_top (3/10) --
// then a full drain. Every exec_top result folds into
// the checksum by (check * 131 + got) % 1000000007.
// Generation is inside the timed region for every
// implementation. The map is open addressing with
// linear probing and tombstones, sized once per case
// for the at most 2n taskIds the case can create.

#include <stdio.h>
#include <stdlib.h>
#include <string.h>

typedef long long i64;

typedef struct {
    i64 task_id;
    i64 user_id;
    i64 priority;
    int state; /* 0 empty, 1 live, 2 tombstone */
} Slot;

typedef struct {
    Slot *slots;
    size_t mask;
    /* heap entries, largest (priority, task_id) first */
    i64 *heap_priority;
    i64 *heap_task;
    size_t heap_len;
    size_t heap_cap;
} TaskManager;

static size_t hash_of(i64 task_id) {
    unsigned long long x =
        (unsigned long long)task_id * 2654435761ULL;
    return (size_t)(x >> 32);
}

/* slot for task_id, or the first reusable slot */
static Slot *map_slot(TaskManager *tm, i64 task_id) {
    size_t i = hash_of(task_id) & tm->mask;
    Slot *reuse = NULL;
    for (;;) {
        Slot *slot = &tm->slots[i];
        if (slot->state == 0) {
            return reuse != NULL ? reuse : slot;
        }
        if (slot->state == 2) {
            if (reuse == NULL) {
                reuse = slot;
            }
        } else if (slot->task_id == task_id) {
            return slot;
        }
        i = (i + 1) & tm->mask;
    }
}

static Slot *map_find(TaskManager *tm, i64 task_id) {
    Slot *slot = map_slot(tm, task_id);
    if (slot->state == 1 && slot->task_id == task_id) {
        return slot;
    }
    return NULL;
}

static int entry_before(i64 p1, i64 t1, i64 p2, i64 t2) {
    return p1 > p2 || (p1 == p2 && t1 > t2);
}

static void heap_push(TaskManager *tm, i64 priority,
                      i64 task_id) {
    if (tm->heap_len == tm->heap_cap) {
        tm->heap_cap = tm->heap_cap ? tm->heap_cap * 2 : 1024;
        tm->heap_priority = realloc(
            tm->heap_priority,
            tm->heap_cap * sizeof(i64));
        tm->heap_task = realloc(tm->heap_task,
                                tm->heap_cap * sizeof(i64));
    }
    size_t i = tm->heap_len++;
    tm->heap_priority[i] = priority;
    tm->heap_task[i] = task_id;
    while (i > 0) {
        size_t parent = (i - 1) / 2;
        if (!entry_before(tm->heap_priority[i],
                          tm->heap_task[i],
                          tm->heap_priority[parent],
                          tm->heap_task[parent])) {
            break;
        }
        i64 p = tm->heap_priority[i];
        i64 t = tm->heap_task[i];
        tm->heap_priority[i] = tm->heap_priority[parent];
        tm->heap_task[i] = tm->heap_task[parent];
        tm->heap_priority[parent] = p;
        tm->heap_task[parent] = t;
        i = parent;
    }
}

/* pop the largest entry; returns 0 when empty */
static int heap_pop(TaskManager *tm, i64 *priority,
                    i64 *task_id) {
    if (tm->heap_len == 0) {
        return 0;
    }
    *priority = tm->heap_priority[0];
    *task_id = tm->heap_task[0];
    tm->heap_len--;
    if (tm->heap_len > 0) {
        tm->heap_priority[0] =
            tm->heap_priority[tm->heap_len];
        tm->heap_task[0] = tm->heap_task[tm->heap_len];
        size_t i = 0;
        for (;;) {
            size_t left = 2 * i + 1;
            size_t right = 2 * i + 2;
            size_t best = i;
            if (left < tm->heap_len &&
                entry_before(tm->heap_priority[left],
                             tm->heap_task[left],
                             tm->heap_priority[best],
                             tm->heap_task[best])) {
                best = left;
            }
            if (right < tm->heap_len &&
                entry_before(tm->heap_priority[right],
                             tm->heap_task[right],
                             tm->heap_priority[best],
                             tm->heap_task[best])) {
                best = right;
            }
            if (best == i) {
                break;
            }
            i64 p = tm->heap_priority[i];
            i64 t = tm->heap_task[i];
            tm->heap_priority[i] = tm->heap_priority[best];
            tm->heap_task[i] = tm->heap_task[best];
            tm->heap_priority[best] = p;
            tm->heap_task[best] = t;
            i = best;
        }
    }
    return 1;
}

static void tm_init(TaskManager *tm, i64 max_tasks) {
    size_t cap = 1024;
    while (cap < (size_t)(4 * max_tasks + 16)) {
        cap *= 2;
    }
    tm->slots = calloc(cap, sizeof(Slot));
    tm->mask = cap - 1;
    tm->heap_priority = NULL;
    tm->heap_task = NULL;
    tm->heap_len = 0;
    tm->heap_cap = 0;
}

static void tm_free(TaskManager *tm) {
    free(tm->slots);
    free(tm->heap_priority);
    free(tm->heap_task);
}

static void tm_add(TaskManager *tm, i64 user_id,
                   i64 task_id, i64 priority) {
    Slot *slot = map_slot(tm, task_id);
    slot->task_id = task_id;
    slot->user_id = user_id;
    slot->priority = priority;
    slot->state = 1;
    heap_push(tm, priority, task_id);
}

static void tm_edit(TaskManager *tm, i64 task_id,
                    i64 new_priority) {
    Slot *slot = map_find(tm, task_id);
    if (slot != NULL) {
        tm_add(tm, slot->user_id, task_id, new_priority);
    }
}

static void tm_rmv(TaskManager *tm, i64 task_id) {
    Slot *slot = map_find(tm, task_id);
    if (slot != NULL) {
        slot->state = 2;
    }
}

static i64 tm_exec_top(TaskManager *tm) {
    i64 priority;
    i64 task_id;
    while (heap_pop(tm, &priority, &task_id)) {
        Slot *slot = map_find(tm, task_id);
        if (slot != NULL && slot->priority == priority) {
            i64 user_id = slot->user_id;
            slot->state = 2;
            return user_id;
        }
    }
    return -1;
}

static i64 next_random(i64 *seed) {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    return *seed / 65536;
}

static i64 fold(i64 check, i64 got) {
    return (check * 131 + got) % 1000000007;
}

int main(void) {
    i64 seed = 3408;
    i64 check = 0;
    for (int c = 0; c < 20; c++) {
        i64 n = 1 + next_random(&seed) % 16384;
        TaskManager tm;
        tm_init(&tm, 2 * n);
        for (i64 task_id = 0; task_id < n; task_id++) {
            i64 user = next_random(&seed) % 1000;
            i64 priority = next_random(&seed) % 1000000;
            tm_add(&tm, user, task_id, priority);
        }
        i64 added = 0;
        for (i64 i = 0; i < n; i++) {
            i64 rk = next_random(&seed);
            i64 ra = next_random(&seed);
            i64 rb = next_random(&seed);
            if (rk % 10 < 3) {
                tm_edit(&tm, ra % n, rb % 1000000);
            } else if (rk % 10 < 5) {
                tm_rmv(&tm, ra % n);
            } else if (rk % 10 < 7) {
                tm_add(&tm, ra % 1000, n + added,
                       rb % 1000000);
                added++;
            } else {
                check = fold(check, tm_exec_top(&tm));
            }
        }
        for (;;) {
            i64 got = tm_exec_top(&tm);
            check = fold(check, got);
            if (got == -1) {
                break;
            }
        }
        tm_free(&tm);
    }
    printf("20 random cases: checksum %lld\n", check);
    return 0;
}
