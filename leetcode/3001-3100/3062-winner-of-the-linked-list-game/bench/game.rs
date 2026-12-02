// LeetCode #3062 -- the bench twin of game.kara in Rust, the list
// LeetCode's `Option<Box<ListNode>>`, walked by reference.
struct ListNode {
    val: i64,
    next: Option<Box<ListNode>>,
}

fn game_result(head: &Option<Box<ListNode>>) -> &'static str {
    let mut even = 0;
    let mut odd = 0;
    let mut cur = head;
    while let Some(first) = cur {
        let second = first.next.as_ref().unwrap();
        if first.val > second.val {
            even += 1;
        } else {
            odd += 1;
        }
        cur = &second.next;
    }
    if even > odd {
        "Even"
    } else if odd > even {
        "Odd"
    } else {
        "Tie"
    }
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn main() {
    let (count, pairs, rounds) = (10000, 50, 150);
    let mut seed = 3062;
    let mut lists: Vec<Option<Box<ListNode>>> = Vec::new();
    for _ in 0..count {
        let mut values = Vec::new();
        for _ in 0..pairs {
            values.push(2 + 2 * (next_random(&mut seed) % 50));
            values.push(1 + 2 * (next_random(&mut seed) % 50));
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
            let result = game_result(head);
            let k = if result == "Even" { 1 } else if result == "Odd" { 2 } else { 3 };
            check = (check * 31 + k + round) % 1000000007;
        }
    }
    println!("{} lists of {} nodes, {} rounds: checksum {}", count, 2 * pairs, rounds, check);
}
