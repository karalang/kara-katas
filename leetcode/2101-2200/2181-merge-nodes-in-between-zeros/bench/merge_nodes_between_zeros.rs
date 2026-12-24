// LeetCode #2181 bench -- Rust: the star arm (rebuild the list as
// shared nodes -- Rc<RefCell<Node>> is Rust's spelling of Kara's
// shared struct -- walk it accumulating each between-zeros
// segment, append one output node per segment onto a
// dummy-headed output list, collect it back into a Vec) on 2000
// random lists from the LCG: 40..60 segments of 10..30 values in
// 1..1000 between zeros. The checksum folds in the output length
// and then each segment sum.
use std::cell::RefCell;
use std::rc::Rc;

struct Node {
    val: i64,
    next: Option<Rc<RefCell<Node>>>,
}

fn build_list(head: &[i64]) -> Option<Rc<RefCell<Node>>> {
    let dummy = Rc::new(RefCell::new(Node { val: 0, next: None }));
    let mut tail = Rc::clone(&dummy);
    for &v in head {
        let node = Rc::new(RefCell::new(Node { val: v, next: None }));
        tail.borrow_mut().next = Some(Rc::clone(&node));
        tail = node;
    }
    let head = dummy.borrow_mut().next.take();
    head
}

fn merge_nodes_between_zeros(head: &[i64]) -> Vec<i64> {
    let dummy = Rc::new(RefCell::new(Node { val: 0, next: None }));
    let mut tail = Rc::clone(&dummy);
    let mut sum: i64 = 0;
    let mut current = build_list(head);
    while let Some(node) = current {
        let (val, next) = {
            let borrowed = node.borrow();
            (borrowed.val, borrowed.next.clone())
        };
        if val == 0 {
            if sum > 0 {
                let out = Rc::new(RefCell::new(Node { val: sum, next: None }));
                tail.borrow_mut().next = Some(Rc::clone(&out));
                tail = out;
                sum = 0;
            }
        } else {
            sum += val;
        }
        current = next;
    }
    let mut result: Vec<i64> = Vec::new();
    let head = dummy.borrow_mut().next.take();
    let mut cur = head;
    while let Some(node) = cur {
        let (val, next) = {
            let borrowed = node.borrow();
            (borrowed.val, borrowed.next.clone())
        };
        result.push(val);
        cur = next;
    }
    result
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn main() {
    let mut seed: i64 = 2181;
    let mut check: i64 = 0;
    for _ in 0..2000 {
        let mut head: Vec<i64> = Vec::new();
        head.push(0);
        let segments = 40 + next_random(&mut seed) % 21;
        for _ in 0..segments {
            let len = 10 + next_random(&mut seed) % 21;
            for _ in 0..len {
                head.push(1 + next_random(&mut seed) % 1000);
            }
            head.push(0);
        }
        let out = merge_nodes_between_zeros(&head);
        check = (check * 131 + out.len() as i64) % 1000000007;
        for got in out {
            check = (check * 131 + got) % 1000000007;
        }
    }
    println!("2000 random cases: checksum {}", check);
}
