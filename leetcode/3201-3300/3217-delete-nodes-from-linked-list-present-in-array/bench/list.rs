// Mirror of list.kara (the ★ arm) and its bench: LeetCode's
// `Option<Box<ListNode>>` list, a `HashSet` of the values to delete, and
// a dummy node in front of the head.
use std::collections::HashSet;

struct ListNode {
    val: i64,
    next: Option<Box<ListNode>>,
}

fn build(values: &[i64]) -> Option<Box<ListNode>> {
    let mut head: Option<Box<ListNode>> = None;
    for &v in values.iter().rev() {
        head = Some(Box::new(ListNode { val: v, next: head }));
    }
    head
}

fn values_of(head: Option<Box<ListNode>>) -> Vec<i64> {
    let mut out: Vec<i64> = Vec::new();
    let mut cur = &head;
    while let Some(node) = cur {
        out.push(node.val);
        cur = &node.next;
    }
    out
}

fn modified_list(nums: &[i64], head: Option<Box<ListNode>>) -> Option<Box<ListNode>> {
    let banned: HashSet<i64> = nums.iter().cloned().collect();
    let mut dummy = Box::new(ListNode { val: 0, next: head });
    let mut prev = &mut dummy;
    while let Some(mut node) = prev.next.take() {
        if banned.contains(&node.val) {
            prev.next = node.next.take();
        } else {
            prev.next = Some(node);
            prev = prev.next.as_mut().unwrap();
        }
    }
    dummy.next
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn main() {
    let mut seed = 3217;
    let values: Vec<i64> = (0..100000).map(|_| 1 + next_random(&mut seed) % 30000).collect();
    let nums: Vec<i64> = (0..20000).map(|_| 1 + next_random(&mut seed) % 30000).collect();
    let mut total: i64 = 0;
    let mut check: i64 = 0;
    for r in 0..120 {
        let left = values_of(modified_list(&nums, build(&values)));
        total += left.len() as i64;
        check = (check * 31 + left[r % left.len()]) % 1000000007;
    }
    println!("100000 nodes, 20000 values to delete, 120 rounds: kept sum {}, checksum {}", total, check);
}
