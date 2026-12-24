/* LeetCode #2590 bench -- C: the star arm (tasks grouped
   by owner, queries sorting the owner's unfinished
   tasks) on 20 random cases
    from the LCG: 1..16384 adds each over 50 users, due
    dates 1..100000, descriptions from a 64-name pool, tags
    P0..P3 by mask; then every third task completed by its
    owner and every seventh (not already completed)
    attempted by the wrong user, then get_all and one tag
    query for each of the 50 users, results folded into the
    checksum by pool index.
   The owner map is a small open-addressing hash table
   where the others use their standard map; descriptions
   and tags point into static pools where the others
   clone strings. */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

typedef struct {
    long long id;
    long long due;
    const char *desc;
    const char *tags[4];
    int ntags;
    int done;
} Task;

typedef struct {
    long long user;
    Task *tasks;
    long long len;
    long long cap;
    int used;
} Bucket;

#define SLOTS 128

typedef struct {
    long long next_id;
    Bucket buckets[SLOTS];
} TodoList;

static Bucket *bucket_for(TodoList *todo, long long user,
                          int create) {
    long long slot = (user * 2654435761LL) % SLOTS;
    if (slot < 0) slot += SLOTS;
    while (todo->buckets[slot].used
           && todo->buckets[slot].user != user) {
        slot = (slot + 1) % SLOTS;
    }
    Bucket *bucket = &todo->buckets[slot];
    if (!bucket->used && create) {
        bucket->used = 1;
        bucket->user = user;
        bucket->tasks = NULL;
        bucket->len = 0;
        bucket->cap = 0;
    }
    return bucket->used ? bucket : NULL;
}

static long long add_task(TodoList *todo, long long user,
                          const char *desc, long long due,
                          const char **tags, int ntags) {
    long long id = todo->next_id++;
    Bucket *bucket = bucket_for(todo, user, 1);
    if (bucket->len == bucket->cap) {
        bucket->cap = bucket->cap ? bucket->cap * 2 : 16;
        bucket->tasks = realloc(bucket->tasks,
            sizeof(Task) * (size_t)bucket->cap);
    }
    Task *task = &bucket->tasks[bucket->len++];
    task->id = id;
    task->due = due;
    task->desc = desc;
    task->ntags = ntags;
    for (int i = 0; i < ntags; i++) task->tags[i] = tags[i];
    task->done = 0;
    return id;
}

static int before(const void *pa, const void *pb) {
    const Task *a = *(Task *const *)pa;
    const Task *b = *(Task *const *)pb;
    if (a->due != b->due) return a->due < b->due ? -1 : 1;
    if (a->id != b->id) return a->id < b->id ? -1 : 1;
    return 0;
}

/* collect the owner's unfinished tasks (with `tag` when
   non-NULL) into `out`, sorted by (due, id); returns
   the count */
static long long query(TodoList *todo, long long user,
                       const char *tag, Task ***out) {
    Bucket *bucket = bucket_for(todo, user, 0);
    *out = NULL;
    if (!bucket) return 0;
    Task **open = malloc(sizeof(Task *)
                         * (size_t)(bucket->len + 1));
    long long count = 0;
    for (long long i = 0; i < bucket->len; i++) {
        Task *task = &bucket->tasks[i];
        if (task->done) continue;
        if (tag) {
            int has = 0;
            for (int j = 0; j < task->ntags; j++) {
                if (strcmp(task->tags[j], tag) == 0) has = 1;
            }
            if (!has) continue;
        }
        open[count++] = task;
    }
    qsort(open, (size_t)count, sizeof(Task *), before);
    *out = open;
    return count;
}

static void complete_task(TodoList *todo, long long user,
                          long long task_id) {
    Bucket *bucket = bucket_for(todo, user, 0);
    if (!bucket) return;
    for (long long i = 0; i < bucket->len; i++) {
        if (bucket->tasks[i].id == task_id) {
            bucket->tasks[i].done = 1;
        }
    }
}

static long long next_random(long long *seed) {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    return *seed / 65536;
}

static long long fold(long long check, long long value) {
    return (check * 131 + value + 1) % 1000000007;
}

static char pool[64][8];
static const char *tag_names[4] = {"P0", "P1", "P2", "P3"};

static long long code_of(const char *desc) {
    for (long long i = 0; i < 64; i++) {
        if (strcmp(pool[i], desc) == 0) return i;
    }
    return -1;
}

int main(void) {
    for (int i = 0; i < 64; i++) sprintf(pool[i], "D%d", i);
    long long seed = 2590;
    long long check = 0;
    for (int c = 0; c < 20; c++) {
        long long n = 1 + next_random(&seed) % 16384;
        TodoList *todo = calloc(1, sizeof(TodoList));
        todo->next_id = 1;
        long long *owners = malloc(sizeof(long long)
                                   * (size_t)n);
        for (long long i = 0; i < n; i++) {
            long long user = 1 + next_random(&seed) % 50;
            long long due = 1 + next_random(&seed) % 100000;
            long long code = next_random(&seed) % 64;
            long long mask = next_random(&seed) % 16;
            const char *tags[4];
            int ntags = 0;
            long long rest = mask;
            for (int t = 0; t < 4; t++) {
                if (rest % 2 == 1) tags[ntags++] = tag_names[t];
                rest /= 2;
            }
            long long id = add_task(todo, user, pool[code],
                                    due, tags, ntags);
            check = fold(check, id);
            owners[i] = user;
        }
        for (long long id = 1; id <= n; id++) {
            if (id % 3 == 0) {
                complete_task(todo, owners[id - 1], id);
            } else if (id % 7 == 0) {
                complete_task(todo, owners[id - 1] % 50 + 1,
                              id);
            }
        }
        for (long long user = 1; user <= 50; user++) {
            Task **got;
            long long count = query(todo, user, NULL, &got);
            check = fold(check, count);
            for (long long i = 0; i < count; i++) {
                check = fold(check, code_of(got[i]->desc));
            }
            free(got);
            count = query(todo, user, tag_names[user % 4],
                          &got);
            check = fold(check, count);
            for (long long i = 0; i < count; i++) {
                check = fold(check, code_of(got[i]->desc));
            }
            free(got);
        }
        for (int s = 0; s < SLOTS; s++) {
            free(todo->buckets[s].tasks);
        }
        free(todo);
        free(owners);
    }
    printf("20 random cases: checksum %lld\n", check);
    return 0;
}
