// LeetCode #2689 bench -- Rust: the star arm (iterative
// descent on the stored lengths) on one balanced rope of
// 8192 leaves of 8 lowercase letters each from the LCG at
// seed 2689 (65536 characters), built once, then 500000
// random k queries from the same LCG stream; each query
// folds k and the answer's character code into the checksum.
// Generation and tree building are inside the timed region.

struct RopeTreeNode {
    len: i64,
    val: String,
    left: Option<Box<RopeTreeNode>>,
    right: Option<Box<RopeTreeNode>>,
}

fn leaf(s: String) -> Box<RopeTreeNode> {
    Box::new(RopeTreeNode { len: 0, val: s, left: None, right: None })
}

fn subtree_len(node: &RopeTreeNode) -> i64 {
    if node.len > 0 { node.len } else { node.val.len() as i64 }
}

fn internal(left: Option<Box<RopeTreeNode>>,
            right: Option<Box<RopeTreeNode>>) -> Box<RopeTreeNode> {
    let mut total = 0;
    if let Some(l) = &left { total += subtree_len(l); }
    if let Some(r) = &right { total += subtree_len(r); }
    Box::new(RopeTreeNode {
        len: total, val: String::new(), left, right })
}

fn build_balanced(leaves: &[String], lo: usize,
                  hi: usize) -> Box<RopeTreeNode> {
    if hi - lo == 1 { return leaf(leaves[lo].clone()); }
    let mid = (lo + hi) / 2;
    internal(Some(build_balanced(leaves, lo, mid)),
             Some(build_balanced(leaves, mid, hi)))
}

fn get_kth_character(root: &RopeTreeNode, k0: i64) -> u8 {
    let mut node = root;
    let mut k = k0;
    loop {
        if node.len == 0 {
            return node.val.as_bytes()[(k - 1) as usize];
        }
        let left_len = match &node.left {
            Some(l) => subtree_len(l),
            None => 0,
        };
        if k <= left_len {
            node = node.left.as_ref().unwrap();
        } else {
            k -= left_len;
            node = node.right.as_ref().unwrap();
        }
    }
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn fold(check: i64, got: i64) -> i64 {
    (check * 131 + got) % 1000000007
}

fn main() {
    let alphabet = b"abcdefghijklmnopqrstuvwxyz";
    let mut seed: i64 = 2689;
    let mut leaves: Vec<String> = Vec::new();
    for _ in 0..8192 {
        let mut s = String::new();
        for _ in 0..8 {
            s.push(alphabet[(next_random(&mut seed) % 26) as usize]
                   as char);
        }
        leaves.push(s);
    }
    let root = build_balanced(&leaves, 0, 8192);
    let mut check: i64 = 0;
    for _ in 0..500000 {
        let k = 1 + next_random(&mut seed) % 65536;
        check = fold(fold(check, k),
                     get_kth_character(&root, k) as i64);
    }
    println!("8192 leaves, 500000 queries: checksum {}", check);
}
