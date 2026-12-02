// LeetCode #3063 -- the bench twin of freq.kara in Rust: a `HashMap` of
// counts, then a new `Option<Box<ListNode>>` list built from them.
use std::collections::HashMap;

struct ListNode {
    val: i64,
    next: Option<Box<ListNode>>,
}

fn frequencies_of_elements(head: &Option<Box<ListNode>>) -> Option<Box<ListNode>> {
    let mut counts: HashMap<i64, i64> = HashMap::new();
    let mut cur = head;
    while let Some(node) = cur {
        *counts.entry(node.val).or_insert(0) += 1;
        cur = &node.next;
    }
    let mut result: Option<Box<ListNode>> = None;
    for &count in counts.values() {
        result = Some(Box::new(ListNode { val: count, next: result }));
    }
    result
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn main() {
    let (count, nodes, rounds) = (10000, 100, 20i64);
    let mut seed = 3063;
    let mut lists: Vec<Option<Box<ListNode>>> = Vec::new();
    for _ in 0..count {
        let top = [10, 100, 100000][(next_random(&mut seed) % 3) as usize];
        let mut values = Vec::new();
        for _ in 0..nodes {
            values.push(1 + next_random(&mut seed) % top);
        }
        let mut head: Option<Box<ListNode>> = None;
        for &v in values.iter().rev() {
            head = Some(Box::new(ListNode { val: v, next: head }));
        }
        lists.push(head);
    }
    let mut check: i64 = 0;
    for round in 0..rounds {
        for head in lists.iter() {
            let mut sum = 0;
            let result = frequencies_of_elements(head);
            let mut cur = &result;
            while let Some(node) = cur {
                sum += node.val * node.val + 1000;
                cur = &node.next;
            }
            check = (check * 31 + sum + round) % 1000000007;
        }
    }
    println!("{} lists of {} nodes, {} rounds: checksum {}", count, nodes, rounds, check);
}
