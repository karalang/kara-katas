// LeetCode #2641 bench -- Rust: the star arm
// (breadth-first level sums with sibling/family sums) on
// 100 rounds of 32767-slot complete trees with values
// 1..9 from the LCG at seed 2641, each round's length and
// every output slot (shifted by one) folded into the
// checksum. Generation is inside the timed region.

use std::collections::VecDeque;

fn replace_value_in_tree(level: &[i64]) -> Vec<i64> {
    let mut out = level.to_vec();
    if level.is_empty() || level[0] == -1 {
        return out;
    }
    out[0] = 0;
    let mut queue: VecDeque<usize> = VecDeque::new();
    queue.push_back(0);
    while !queue.is_empty() {
        let parents: Vec<usize> = queue.drain(..).collect();
        let mut next_total: i64 = 0;
        for &p in &parents {
            for child in [2 * p + 1, 2 * p + 2] {
                if child < level.len() && level[child] != -1 {
                    next_total += level[child];
                }
            }
        }
        for &p in &parents {
            let mut family: i64 = 0;
            for child in [2 * p + 1, 2 * p + 2] {
                if child < level.len() && level[child] != -1 {
                    family += level[child];
                }
            }
            for child in [2 * p + 1, 2 * p + 2] {
                if child < level.len() && level[child] != -1 {
                    out[child] = next_total - family;
                    queue.push_back(child);
                }
            }
        }
    }
    out
}

fn main() {
    let mut seed: i64 = 2641;
    let mut next_random = move || {
        seed = (seed * 1103515245 + 12345) % 2147483648;
        seed / 65536
    };
    let fold = |check: i64, got: i64| (check * 131 + got) % 1000000007;
    let mut check: i64 = 0;
    for _ in 0..100 {
        let level: Vec<i64> =
            (0..32767).map(|_| next_random() % 9 + 1).collect();
        let out = replace_value_in_tree(&level);
        check = fold(check, out.len() as i64);
        for v in &out {
            check = fold(check, v + 1);
        }
    }
    println!("100 rounds of 32767 complete-tree: checksum {}", check);
}
