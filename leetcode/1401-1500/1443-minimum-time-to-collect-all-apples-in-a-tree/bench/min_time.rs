// LeetCode #1443 bench -- Rust: recursive DFS, same workload.
fn dfs(node: usize, parent: i64, adj: &[Vec<usize>], has_apple: &[bool]) -> i64 {
    let mut total = 0i64;
    for &next in &adj[node] {
        if next as i64 != parent {
            total += dfs(next, node as i64, adj, has_apple);
        }
    }
    if node != 0 && (total > 0 || has_apple[node]) { total + 2 } else { total }
}
fn min_time(n: usize, edges: &[(usize, usize)], has_apple: &[bool]) -> i64 {
    let mut adj: Vec<Vec<usize>> = vec![Vec::new(); n];
    for &(a, b) in edges {
        adj[a].push(b);
        adj[b].push(a);
    }
    dfs(0, -1, &adj, has_apple)
}
fn main() {
    let mut seed: i64 = 1443;
    let mut check: i64 = 0;
    for _ in 0..50 {
        let edges: Vec<(usize, usize)> = (1..100000usize).map(|i| ((i - 1) / 2, i)).collect();
        let mut apples = Vec::with_capacity(100000);
        for _ in 0..100000 {
            seed = (seed * 1103515245 + 12345) % 2147483648;
            apples.push((seed / 65536) % 7 == 0);
        }
        check = (check * 131 + min_time(100000, &edges, &apples)) % 1000000007;
    }
    println!("50 rounds of 100000 nodes: checksum {}", check);
}
