// LeetCode #3425 bench -- Rust: the star arm
// (sliding-window DFS with a last-occurrence HashMap
// and root-distance prefixes) on 50 trees from the
// LCG, each 20000 nodes: nums[i] in 0..63, and node
// i > 0 attached to a uniform earlier parent with
// length 1..10. Both answer components fold into the
// checksum. Generation is inside the timed region.

use std::collections::HashMap;

struct Frame {
    node: i64,
    parent: i64,
    depth: i64,
    dist: i64,
    stage: i64,
    prev_last: i64,
    old_left: i64,
}

fn longest_special_path(edges: &[[i64; 3]], nums: &[i64]) -> [i64; 2] {
    let n = nums.len();
    if n == 0 {
        return [0, 0];
    }
    let mut adj: Vec<Vec<(i64, i64)>> = vec![Vec::new(); n];
    for e in edges {
        adj[e[0] as usize].push((e[1], e[2]));
        adj[e[1] as usize].push((e[0], e[2]));
    }
    let mut last: HashMap<i64, i64> = HashMap::new();
    let mut prefix: Vec<i64> = Vec::new();
    let mut left: i64 = 0;
    let mut best_len: i64 = 0;
    let mut best_nodes: i64 = 1;
    let mut stack: Vec<Frame> = vec![Frame {
        node: 0,
        parent: -1,
        depth: 0,
        dist: 0,
        stage: 0,
        prev_last: -1,
        old_left: 0,
    }];
    while let Some(fr) = stack.pop() {
        if fr.stage == 1 {
            if fr.prev_last < 0 {
                last.remove(&nums[fr.node as usize]);
            } else {
                last.insert(nums[fr.node as usize], fr.prev_last);
            }
            left = fr.old_left;
            continue;
        }
        let v = nums[fr.node as usize];
        let prev = last.get(&v).copied().unwrap_or(-1);
        let old_left = left;
        if prev + 1 > left {
            left = prev + 1;
        }
        last.insert(v, fr.depth);
        if prefix.len() as i64 == fr.depth {
            prefix.push(fr.dist);
        } else {
            prefix[fr.depth as usize] = fr.dist;
        }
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
            old_left,
        });
        let nbrs = &adj[fr.node as usize];
        for i in 0..nbrs.len() {
            let (to, w) = nbrs[nbrs.len() - 1 - i];
            if to != fr.parent {
                stack.push(Frame {
                    node: to,
                    parent: fr.node,
                    depth: fr.depth + 1,
                    dist: fr.dist + w,
                    stage: 0,
                    prev_last: -1,
                    old_left: 0,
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
    let mut seed: i64 = 3425;
    let mut check: i64 = 0;
    for _q in 0..50 {
        let mut edges: Vec<[i64; 3]> = Vec::new();
        let mut nums: Vec<i64> = Vec::new();
        for i in 0..20000i64 {
            nums.push(next_random(&mut seed) % 64);
            if i > 0 {
                let p = next_random(&mut seed) % i;
                edges.push([p, i, 1 + next_random(&mut seed) % 10]);
            }
        }
        let got = longest_special_path(&edges, &nums);
        check = (check * 131 + got[0]) % 1000000007;
        check = (check * 131 + got[1]) % 1000000007;
    }
    println!("50 queries: checksum {}", check);
}
