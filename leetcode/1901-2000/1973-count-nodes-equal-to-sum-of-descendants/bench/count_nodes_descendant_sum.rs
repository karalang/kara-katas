// LeetCode #1973 bench -- Rust: the star arm (build a boxed
// Node tree from the level-order array, then a post-order walk
// returning (subtree sum, matching count)) on 100 rounds of
// 32767-slot complete trees, values in 0..5 from the LCG.
struct Node {
    val: i64,
    left: Option<Box<Node>>,
    right: Option<Box<Node>>,
}

fn build(level: &[i64], i: usize) -> Option<Box<Node>> {
    if i >= level.len() || level[i] == -1 {
        return None;
    }
    Some(Box::new(Node {
        val: level[i],
        left: build(level, 2 * i + 1),
        right: build(level, 2 * i + 2),
    }))
}

fn post(node: &Option<Box<Node>>) -> (i64, i64) {
    match node {
        None => (0, 0),
        Some(n) => {
            let (ls, lc) = post(&n.left);
            let (rs, rc) = post(&n.right);
            let hit = if n.val == ls + rs { 1 } else { 0 };
            (n.val + ls + rs, lc + rc + hit)
        }
    }
}

fn count_nodes_descendant_sum(level: &[i64]) -> i64 {
    post(&build(level, 0)).1
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn bench_case(seed: &mut i64, n: i64) -> Vec<i64> {
    let mut a: Vec<i64> = vec![0; n as usize];
    for slot in a.iter_mut() {
        *slot = next_random(seed) % 6;
    }
    a
}

fn main() {
    let mut seed: i64 = 1973;
    let mut check: i64 = 0;
    for _ in 0..100 {
        let got = count_nodes_descendant_sum(&bench_case(&mut seed, 32767));
        check = (check * 131 + got) % 1000000007;
    }
    println!("100 rounds of 32767 complete-tree: checksum {}", check);
}
