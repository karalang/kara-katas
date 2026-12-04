// LeetCode #3319 -- the bench in Rust, the ★ arm over LeetCode's own
// `Rc<RefCell<TreeNode>>`: after the children, a node heads a perfect
// subtree when both children do with the same height; the sizes are
// sorted falling and the k-th read off, or -1. 1500 trees of 2000 nodes.
use std::cell::RefCell;
use std::rc::Rc;

#[allow(dead_code)]
struct TreeNode {
    val: i32,
    left: Option<Rc<RefCell<TreeNode>>>,
    right: Option<Rc<RefCell<TreeNode>>>,
}

type Node = Rc<RefCell<TreeNode>>;

fn perfect_height(node: &Option<Node>, sizes: &mut Vec<i64>) -> i64 {
    match node {
        None => 0,
        Some(n) => {
            let n = n.borrow();
            let left = perfect_height(&n.left, sizes);
            let right = perfect_height(&n.right, sizes);
            if left < 0 || left != right {
                return -1;
            }
            sizes.push((1i64 << (left + 1)) - 1);
            left + 1
        }
    }
}

fn kth_largest_perfect_subtree(root: &Option<Node>, k: i64) -> i64 {
    let mut sizes: Vec<i64> = Vec::new();
    perfect_height(root, &mut sizes);
    sizes.sort();
    sizes.reverse();
    if k <= sizes.len() as i64 {
        sizes[(k - 1) as usize]
    } else {
        -1
    }
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn new_node(val: i64) -> Node {
    Rc::new(RefCell::new(TreeNode { val: val as i32, left: None, right: None }))
}

fn random_tree(seed: &mut i64, count: usize, percent: i64) -> Node {
    let root = new_node(1 + next_random(seed) % 2000);
    let mut queue: Vec<Node> = vec![Rc::clone(&root)];
    let mut head = 0;
    while head < queue.len() && queue.len() < count {
        let node = Rc::clone(&queue[head]);
        head += 1;
        if next_random(seed) % 100 < percent {
            let c = new_node(1 + next_random(seed) % 2000);
            node.borrow_mut().left = Some(Rc::clone(&c));
            queue.push(c);
        }
        if queue.len() < count && next_random(seed) % 100 < percent {
            let c = new_node(1 + next_random(seed) % 2000);
            node.borrow_mut().right = Some(Rc::clone(&c));
            queue.push(c);
        }
    }
    root
}

fn main() {
    // 1500 trees of 2000 nodes, the constraints' most, each child present
    // with chance 90 to 99 in 100, each asked for k from 1 to 1024, all
    // drawn before any is answered
    let mut seed: i64 = 3319;
    let mut cases: Vec<(Option<Node>, i64)> = Vec::new();
    for _ in 0..1500 {
        let percent = 90 + next_random(&mut seed) % 10;
        let tree = random_tree(&mut seed, 2000, percent);
        cases.push((Some(tree), 1 + next_random(&mut seed) % 1024));
    }
    let mut total: i64 = 0;
    let mut check: i64 = 0;
    for (tree, k) in &cases {
        let size = kth_largest_perfect_subtree(tree, *k);
        total += size;
        check = (check * 31 + size + 1) % 1000000007;
    }
    println!("{} trees of 2000 nodes: sum {}, checksum {}", cases.len(), total, check);
}
