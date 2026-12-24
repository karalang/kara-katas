// LeetCode #2674 bench -- Rust: the star arm (rebuild the cycle
// as shared nodes -- Rc<RefCell<Node>> is Rust's spelling of
// Kara's shared struct -- slow/fast pointers to the first
// half's tail, rewire two next fields, collect both cycles) on
// 2000 random cycles from the LCG: 800..1200 nodes, values in
// 0..999. Identity is Rc::ptr_eq, Kara's ref_eq. The checksum
// folds in each half's length and then each value, first half
// then second. The two cycles are reference-count cycles, so
// they leak rather than drop
use std::cell::RefCell;
use std::rc::Rc;

struct Node {
    val: i64,
    next: Option<Rc<RefCell<Node>>>,
}

type Link = Rc<RefCell<Node>>;

fn build_cycle(values: &[i64]) -> Link {
    let head = Rc::new(RefCell::new(Node { val: values[0], next: None }));
    let mut tail = Rc::clone(&head);
    for &v in &values[1..] {
        let node = Rc::new(RefCell::new(Node { val: v, next: None }));
        tail.borrow_mut().next = Some(Rc::clone(&node));
        tail = node;
    }
    tail.borrow_mut().next = Some(Rc::clone(&head));
    head
}

fn nxt(node: &Link) -> Link {
    Rc::clone(node.borrow().next.as_ref().unwrap())
}

fn collect_cycle(head: &Link) -> Vec<i64> {
    let mut result: Vec<i64> = Vec::new();
    let mut current = Rc::clone(head);
    loop {
        result.push(current.borrow().val);
        current = nxt(&current);
        if Rc::ptr_eq(&current, head) {
            break;
        }
    }
    result
}

fn split_circular_linked_list(values: &[i64]) -> [Vec<i64>; 2] {
    let head = build_cycle(values);
    let mut slow = Rc::clone(&head);
    let mut fast = Rc::clone(&head);
    while !Rc::ptr_eq(&nxt(&fast), &head) && !Rc::ptr_eq(&nxt(&nxt(&fast)), &head) {
        slow = nxt(&slow);
        fast = nxt(&nxt(&fast));
    }
    let second = nxt(&slow);
    let mut last = Rc::clone(&second);
    while !Rc::ptr_eq(&nxt(&last), &head) {
        last = nxt(&last);
    }
    slow.borrow_mut().next = Some(Rc::clone(&head));
    last.borrow_mut().next = Some(Rc::clone(&second));
    [collect_cycle(&head), collect_cycle(&second)]
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn main() {
    let mut seed: i64 = 2674;
    let mut check: i64 = 0;
    for _ in 0..2000 {
        let n = 800 + next_random(&mut seed) % 401;
        let mut values: Vec<i64> = Vec::new();
        for _ in 0..n {
            values.push(next_random(&mut seed) % 1000);
        }
        let parts = split_circular_linked_list(&values);
        for part in &parts {
            check = (check * 131 + part.len() as i64) % 1000000007;
            for &got in part {
                check = (check * 131 + got) % 1000000007;
            }
        }
    }
    println!("2000 random cases: checksum {}", check);
}
