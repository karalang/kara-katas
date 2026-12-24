// LeetCode #3486 bench -- Rust: the star arm (DFS
// keeping the two largest previous-occurrence depths
// on the root path; window top is the second-largest
// prev plus one) on 50 trees of 20000 nodes from the
// LCG (seed 3486), each node i > 0 attached to a
// uniform earlier parent with length 1..10, values
// in 0..63. Generation is inside the timed region.
// The checksum folds in both answer components.

use std::collections::HashMap;

struct Frame {
    node: usize,
    parent: i64,
    depth: i64,
    dist: i64,
    stage: i64,
    prev_last: i64,
    old_top1: i64,
    old_top2: i64,
}

fn longest_special_path_ii(edges: &[[i64; 3]], nums: &[i64]) -> [i64; 2] {
    let n = nums.len();
    if n == 0 {
        return [0, 0];
    }
    let mut adj: Vec<Vec<(usize, i64)>> = vec![Vec::new(); n];
    for e in edges {
        adj[e[0] as usize].push((e[1] as usize, e[2]));
        adj[e[1] as usize].push((e[0] as usize, e[2]));
    }
    let mut last: HashMap<i64, i64> = HashMap::new();
    let mut prefix: Vec<i64> = Vec::new();
    let mut top1: i64 = -1;
    let mut top2: i64 = -1;
    let mut best_len: i64 = 0;
    let mut best_nodes: i64 = 1;
    let mut stack: Vec<Frame> = vec![Frame {
        node: 0,
        parent: -1,
        depth: 0,
        dist: 0,
        stage: 0,
        prev_last: -1,
        old_top1: -1,
        old_top2: -1,
    }];
    while let Some(fr) = stack.pop() {
        if fr.stage == 1 {
            if fr.prev_last < 0 {
                last.remove(&nums[fr.node]);
            } else {
                last.insert(nums[fr.node], fr.prev_last);
            }
            top1 = fr.old_top1;
            top2 = fr.old_top2;
            continue;
        }
        let v = nums[fr.node];
        let prev = last.get(&v).copied().unwrap_or(-1);
        let old_top1 = top1;
        let old_top2 = top2;
        if prev > top1 {
            top2 = top1;
            top1 = prev;
        } else if prev > top2 {
            top2 = prev;
        }
        last.insert(v, fr.depth);
        if prefix.len() as i64 == fr.depth {
            prefix.push(fr.dist);
        } else {
            prefix[fr.depth as usize] = fr.dist;
        }
        let left = top2 + 1;
        let cand = fr.dist - prefix[left as usize];
        let nodes = fr.depth - left + 1;
        if cand > best_len || (cand == best_len && nodes < best_nodes) {
            best_len = cand;
            best_nodes = nodes;
        }
        stack.push(Frame {
            node: fr.node,
            parent: fr.parent,
            depth: fr.depth,
            dist: fr.dist,
            stage: 1,
            prev_last: prev,
            old_top1,
            old_top2,
        });
        for i in 0..adj[fr.node].len() {
            let (to, w) = adj[fr.node][adj[fr.node].len() - 1 - i];
            if to as i64 != fr.parent {
                stack.push(Frame {
                    node: to,
                    parent: fr.node as i64,
                    depth: fr.depth + 1,
                    dist: fr.dist + w,
                    stage: 0,
                    prev_last: -1,
                    old_top1: -1,
                    old_top2: -1,
                });
            }
        }
    }
    [best_len, best_nodes]
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn main() {
    let mut seed: i64 = 3486;
    let mut check: i64 = 0;
    for _case in 0..50 {
        let mut edges: Vec<[i64; 3]> = Vec::new();
        for i in 1..20000i64 {
            let p = next_random(&mut seed) % i;
            edges.push([p, i, 1 + next_random(&mut seed) % 10]);
        }
        let mut nums: Vec<i64> = Vec::new();
        for _i in 0..20000 {
            nums.push(next_random(&mut seed) % 64);
        }
        let got = longest_special_path_ii(&edges, &nums);
        check = (check * 131 + got[0]) % 1000000007;
        check = (check * 131 + got[1]) % 1000000007;
    }
    println!("50 random cases: checksum {}", check);
}
