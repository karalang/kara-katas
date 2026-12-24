// LeetCode #2378 bench -- Rust: the star arm (recursive
// blocked/free tree DP, best positive child-edge gain) on 2000
// random cases from the LCG: 1..100 nodes, each node hanging off
// an earlier one, weights -10..10.

fn dfs(node: usize, children: &[Vec<(usize, i64)>]) -> (i64, i64) {
    let mut blocked = 0;
    let mut gain = 0;
    for &(child, w) in &children[node] {
        let (child_blocked, child_free) = dfs(child, children);
        blocked += child_free;
        gain = gain.max(w + child_blocked - child_free);
    }
    (blocked, blocked + gain)
}

fn max_score(edges: &[Vec<i64>]) -> i64 {
    let n = edges.len();
    if n == 0 {
        return 0;
    }
    let mut children: Vec<Vec<(usize, i64)>> = vec![Vec::new(); n];
    for i in 1..n {
        children[edges[i][0] as usize].push((i, edges[i][1]));
    }
    dfs(0, &children).1
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn main() {
    let mut seed: i64 = 2378;
    let mut check: i64 = 0;
    for _ in 0..2000 {
        let n = 1 + next_random(&mut seed) % 100;
        let mut edges: Vec<Vec<i64>> = vec![vec![-1, -1]];
        for i in 1..n {
            let parent = next_random(&mut seed) % i;
            let weight = next_random(&mut seed) % 21 - 10;
            edges.push(vec![parent, weight]);
        }
        let got = max_score(&edges);
        check = (check * 131 + got) % 1000000007;
    }
    println!("2000 random cases: checksum {}", check);
}
