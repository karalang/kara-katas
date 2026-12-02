// LeetCode #2583: Kth Largest Sum in a Binary Tree -- the ★ arm in Rust,
// benched: the same level walk and the same workload as sums.kara, over
// LeetCode's `Rc<RefCell<TreeNode>>`.

use std::cell::RefCell;
use std::rc::Rc;

struct TreeNode {
    val: i32,
    left: Option<Rc<RefCell<TreeNode>>>,
    right: Option<Rc<RefCell<TreeNode>>>,
}

type Node = Rc<RefCell<TreeNode>>;

fn kth_largest_level_sum(root: Option<Node>, k: i64) -> i64 {
    let mut sums: Vec<i64> = Vec::new();
    let mut level: Vec<Node> = Vec::new();
    if let Some(r) = root {
        level.push(r);
    }
    while !level.is_empty() {
        let mut sum = 0i64;
        let mut next: Vec<Node> = Vec::new();
        for node in &level {
            let node = node.borrow();
            sum += node.val as i64;
            if let Some(c) = &node.left {
                next.push(c.clone());
            }
            if let Some(c) = &node.right {
                next.push(c.clone());
            }
        }
        sums.push(sum);
        level = next;
    }
    if (sums.len() as i64) < k {
        return -1;
    }
    sums.sort_by(|a, b| b.cmp(a));
    sums[k as usize - 1]
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn wide(seed: &mut i64) -> i64 {
    let hi = next_random(seed);
    hi * 32768 + next_random(seed)
}

fn random_nodes(n: i64, seed: &mut i64) -> Vec<Node> {
    let nodes: Vec<Node> = (0..n)
        .map(|_| Rc::new(RefCell::new(TreeNode { val: (wide(seed) % 1000000 + 1) as i32, left: None, right: None })))
        .collect();
    for k in 1..n as usize {
        let mut at = nodes[(wide(seed) % k as i64) as usize].clone();
        loop {
            if next_random(seed) % 2 == 0 {
                let child = at.borrow().left.clone();
                match child {
                    Some(c) => at = c,
                    None => {
                        at.borrow_mut().left = Some(nodes[k].clone());
                        break;
                    }
                }
            } else {
                let child = at.borrow().right.clone();
                match child {
                    Some(c) => at = c,
                    None => {
                        at.borrow_mut().right = Some(nodes[k].clone());
                        break;
                    }
                }
            }
        }
    }
    nodes
}

fn main() {
    let mut seed = 2583;
    let trees: Vec<Vec<Node>> = (0..4).map(|_| random_nodes(100000, &mut seed)).collect();
    let count = trees.len();
    let mut check: i64 = 0;
    for pass in 0..40i64 {
        for t in 0..count {
            let at = (wide(&mut seed) % 100000) as usize;
            trees[t][at].borrow_mut().val = (wide(&mut seed) % 1000000 + 1) as i32;
        }
        let start = (check % count as i64) as usize;
        for i in 0..count {
            let k = next_random(&mut seed) % 20 + 1;
            let sum = kth_largest_level_sum(Some(trees[(start + i) % count][0].clone()), k);
            check = (check * 31 + sum + 1 + pass) % 1000000007;
        }
    }
    println!("40 passes over 4 trees of 100000 nodes: checksum {}", check);
}
