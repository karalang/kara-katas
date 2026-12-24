// LeetCode #2674 bench -- C: the star arm (rebuild the cycle as
// malloc'd nodes whose last node points back at the head,
// slow/fast pointers to the first half's tail, rewire two next
// fields, collect both cycles) on 2000 random cycles from the
// LCG: 800..1200 nodes, values in 0..999. Identity is pointer
// equality, Kara's ref_eq. The checksum folds in each half's
// length and then each value, first half then second. Each
// cycle is freed node by node after collection, breaking the
// cycle first, as the other implementations' reference counts
// or collectors reclaim theirs.
#include <stdio.h>
#include <stdlib.h>

typedef struct Node {
    long long val;
    struct Node *next;
} Node;

static Node *new_node(long long val) {
    Node *node = malloc(sizeof(Node));
    node->val = val;
    node->next = NULL;
    return node;
}

static Node *build_cycle(const long long *values, long long n) {
    Node *head = new_node(values[0]);
    Node *tail = head;
    for (long long i = 1; i < n; i++) {
        tail->next = new_node(values[i]);
        tail = tail->next;
    }
    tail->next = head;
    return head;
}

/* writes the cycle's values into out, returns their count,
   and frees the cycle node by node */
static long long collect_cycle(Node *head, long long *out) {
    long long count = 0;
    Node *cur = head;
    for (;;) {
        out[count++] = cur->val;
        cur = cur->next;
        if (cur == head) break;
    }
    /* break the cycle at its tail, then free linearly */
    Node *tail = head;
    while (tail->next != head) tail = tail->next;
    tail->next = NULL;
    while (head != NULL) {
        Node *next = head->next;
        free(head);
        head = next;
    }
    return count;
}

/* writes the two halves into out (first then second), returns
   the first half's length; the total is n */
static long long split_circular_linked_list(const long long *values,
                                            long long n, long long *out) {
    Node *head = build_cycle(values, n);
    Node *slow = head;
    Node *fast = head;
    while (fast->next != head && fast->next->next != head) {
        slow = slow->next;
        fast = fast->next->next;
    }
    Node *second = slow->next;
    Node *last = second;
    while (last->next != head) last = last->next;
    slow->next = head;
    last->next = second;
    long long first_len = collect_cycle(head, out);
    collect_cycle(second, out + first_len);
    return first_len;
}

static long long next_random(long long *seed) {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    return *seed / 65536;
}

int main(void) {
    long long seed = 2674;
    long long check = 0;
    long long values[1200];
    long long out[1200];
    for (int c = 0; c < 2000; c++) {
        long long n = 800 + next_random(&seed) % 401;
        for (long long i = 0; i < n; i++) {
            values[i] = next_random(&seed) % 1000;
        }
        long long first_len = split_circular_linked_list(values, n, out);
        long long lens[2] = {first_len, n - first_len};
        long long pos = 0;
        for (int p = 0; p < 2; p++) {
            check = (check * 131 + lens[p]) % 1000000007;
            for (long long i = 0; i < lens[p]; i++) {
                check = (check * 131 + out[pos++]) % 1000000007;
            }
        }
    }
    printf("2000 random cases: checksum %lld\n", check);
    return 0;
}
