// bench: LeetCode #1932 Merge BSTs to Create Single BST, the ★ arm in Rust
// with LeetCode's `Rc<RefCell<TreeNode>>` nodes and std's `HashMap` and
// `HashSet`. The same workload as can_merge.kara.
use std::cell::RefCell;
use std::collections::{HashMap, HashSet, VecDeque};
use std::rc::Rc;

struct TreeNode {
    val: i32,
    left: Option<Rc<RefCell<TreeNode>>>,
    right: Option<Rc<RefCell<TreeNode>>>,
}

type Node = Rc<RefCell<TreeNode>>;

fn can_merge(trees: &[Node]) -> Option<Node> {
    let mut by_root: HashMap<i32, Node> = HashMap::new();
    let mut leaves: HashSet<i32> = HashSet::new();
    for t in trees {
        let n = t.borrow();
        by_root.insert(n.val, Rc::clone(t));
        if let Some(l) = &n.left {
            leaves.insert(l.borrow().val);
        }
        if let Some(r) = &n.right {
            leaves.insert(r.borrow().val);
        }
    }
    let mut top: Option<Node> = None;
    for t in trees {
        if !leaves.contains(&t.borrow().val) {
            if top.is_some() {
                return None;
            }
            top = Some(Rc::clone(t));
        }
    }
    let root = top?;
    by_root.remove(&root.borrow().val);
    if grow(&root, i64::MIN, i64::MAX, &mut by_root) && by_root.is_empty() {
        Some(root)
    } else {
        None
    }
}

fn grow(node: &Node, lo: i64, hi: i64, by_root: &mut HashMap<i32, Node>) -> bool {
    let v = node.borrow().val as i64;
    if v <= lo || v >= hi {
        return false;
    }
    let is_leaf = {
        let n = node.borrow();
        n.left.is_none() && n.right.is_none()
    };
    if is_leaf {
        if let Some(t) = by_root.remove(&(v as i32)) {
            let t = t.borrow();
            let mut n = node.borrow_mut();
            n.left = t.left.clone();
            n.right = t.right.clone();
        }
    }
    let (left, right) = {
        let n = node.borrow();
        (n.left.clone(), n.right.clone())
    };
    let left_ok = match left {
        Some(l) => grow(&l, lo, v, by_root),
        None => true,
    };
    left_ok
        && match right {
            Some(r) => grow(&r, v, hi, by_root),
            None => true,
        }
}

fn leaf(val: i64) -> Node {
    Rc::new(RefCell::new(TreeNode { val: val as i32, left: None, right: None }))
}

fn small_tree(spec: &[i64]) -> Node {
    let root = leaf(spec[0]);
    if spec.len() > 1 && spec[1] != -1 {
        root.borrow_mut().left = Some(leaf(spec[1]));
    }
    if spec.len() > 2 && spec[2] != -1 {
        root.borrow_mut().right = Some(leaf(spec[2]));
    }
    root
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn random_pieces(seed: &mut i64, n: usize, top: i64) -> Vec<Vec<i64>> {
    let mut values: Vec<i64> = Vec::new();
    let mut taken = vec![false; top as usize + 1];
    while values.len() < n {
        let a = next_random(seed);
        let b = next_random(seed);
        let v = 1 + (a * 32768 + b) % top;
        if !taken[v as usize] {
            taken[v as usize] = true;
            values.push(v);
        }
    }
    let mut left = vec![-1i64; n];
    let mut right = vec![-1i64; n];
    for i in 1..n {
        let mut at = 0usize;
        loop {
            if values[i] < values[at] {
                if left[at] == -1 {
                    left[at] = i as i64;
                    break;
                }
                at = left[at] as usize;
            } else {
                if right[at] == -1 {
                    right[at] = i as i64;
                    break;
                }
                at = right[at] as usize;
            }
        }
    }
    let mut pieces: Vec<Vec<i64>> = Vec::new();
    for i in 0..n {
        if i == 0 || left[i] != -1 || right[i] != -1 {
            let l = if left[i] == -1 { -1 } else { values[left[i] as usize] };
            let r = if right[i] == -1 { -1 } else { values[right[i] as usize] };
            if r != -1 {
                pieces.push(vec![values[i], l, r]);
            } else {
                pieces.push(vec![values[i], l]);
            }
        }
    }
    for i in (1..pieces.len()).rev() {
        let j = (next_random(seed) % (i as i64 + 1)) as usize;
        pieces.swap(i, j);
    }
    if next_random(seed) % 6 == 1 {
        let p = (next_random(seed) % pieces.len() as i64) as usize;
        let a = next_random(seed);
        let b = next_random(seed);
        pieces[p][1] = 1 + (a * 32768 + b) % (pieces[p][0] - 1);
    }
    pieces
}

fn fold_tree(root: Option<Node>) -> i64 {
    let mut h = 0i64;
    let mut queue: VecDeque<Node> = VecDeque::new();
    if let Some(r) = root {
        queue.push_back(r);
    }
    while let Some(n) = queue.pop_front() {
        let n = n.borrow();
        h = (h * 31 + n.val as i64) % 1000000007;
        if let Some(l) = &n.left {
            queue.push_back(Rc::clone(l));
        }
        if let Some(r) = &n.right {
            queue.push_back(Rc::clone(r));
        }
    }
    h
}

fn main() {
    let mut seed = 1932i64;
    let mut sets: Vec<Vec<Vec<i64>>> = Vec::new();
    for _ in 0..10 {
        sets.push(random_pieces(&mut seed, 20000, 50000));
    }
    let mut check = 0i64;
    for _ in 0..100 {
        let trees: Vec<Node> = sets[(check % 10) as usize].iter().map(|p| small_tree(p)).collect();
        check = (check * 31 + fold_tree(can_merge(&trees)) + 1) % 1000000007;
    }
    println!("100 calls: checksum {check}");
}
