// LeetCode #2181 bench -- C: the star arm (rebuild the list as
// malloc'd nodes, walk it accumulating each between-zeros
// segment, append one output node per segment onto a
// dummy-headed output list, collect it back into an array) on
// 2000 random lists from the LCG: 40..60 segments of 10..30
// values in 1..1000 between zeros. The checksum folds in the
// output length and then each segment sum. Both lists are freed
// node by node, as the other implementations' reference counts
// reclaim theirs.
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

static void free_list(Node *head) {
    while (head != NULL) {
        Node *next = head->next;
        free(head);
        head = next;
    }
}

/* writes the segment sums into out, returns their count */
static long long merge_nodes_between_zeros(const long long *head, long long n,
                                           long long *out) {
    Node *dummy_in = new_node(0);
    Node *tail_in = dummy_in;
    for (long long i = 0; i < n; i++) {
        tail_in->next = new_node(head[i]);
        tail_in = tail_in->next;
    }
    Node *dummy = new_node(0);
    Node *tail = dummy;
    long long sum = 0;
    for (Node *cur = dummy_in->next; cur != NULL; cur = cur->next) {
        if (cur->val == 0) {
            if (sum > 0) {
                tail->next = new_node(sum);
                tail = tail->next;
                sum = 0;
            }
        } else {
            sum += cur->val;
        }
    }
    long long count = 0;
    for (Node *cur = dummy->next; cur != NULL; cur = cur->next) {
        out[count++] = cur->val;
    }
    free_list(dummy_in);
    free_list(dummy);
    return count;
}

static long long next_random(long long *seed) {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    return *seed / 65536;
}

int main(void) {
    long long seed = 2181;
    long long check = 0;
    /* at most 60 segments of 30 values, plus 61 zeros */
    long long head[60 * 30 + 61];
    long long out[60];
    for (int c = 0; c < 2000; c++) {
        long long n = 0;
        head[n++] = 0;
        long long segments = 40 + next_random(&seed) % 21;
        for (long long s = 0; s < segments; s++) {
            long long len = 10 + next_random(&seed) % 21;
            for (long long v = 0; v < len; v++) {
                head[n++] = 1 + next_random(&seed) % 1000;
            }
            head[n++] = 0;
        }
        long long count = merge_nodes_between_zeros(head, n, out);
        check = (check * 131 + count) % 1000000007;
        for (long long i = 0; i < count; i++) {
            check = (check * 131 + out[i]) % 1000000007;
        }
    }
    printf("2000 random cases: checksum %lld\n", check);
    return 0;
}
