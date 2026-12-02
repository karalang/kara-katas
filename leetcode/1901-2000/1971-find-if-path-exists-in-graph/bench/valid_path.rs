// LeetCode #1971 bench: five graphs of 2 * 10^5 nodes and 2 * 10^5
// random edges drawn once; then 60 calls of the ★ arm, each on the graph,
// source and destination the checksum so far picks.

// the root of `x`'s set, every node on the way pointed at it
fn find(parent: &mut Vec<i64>, x: i64) -> i64 {
    let mut root = x;
    while parent[root as usize] != root {
        root = parent[root as usize];
    }
    let mut y = x;
    while parent[y as usize] != root {
        let next = parent[y as usize];
        parent[y as usize] = root;
        y = next;
    }
    root
}

fn valid_path(n: i64, edges: &[Vec<i64>], source: i64, destination: i64) -> bool {
    // every edge joins its ends' sets in a union-find; a path exists when
    // the source and the destination end in one set
    let mut parent: Vec<i64> = (0..n).collect();
    for e in edges {
        let a = find(&mut parent, e[0]);
        let b = find(&mut parent, e[1]);
        parent[a as usize] = b;
    }
    find(&mut parent, source) == find(&mut parent, destination)
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn main() {
    let mut seed = 1971;
    let n: i64 = 200000;
    let mut graphs: Vec<Vec<Vec<i64>>> = Vec::new();
    for _ in 0..5 {
        let mut edges: Vec<Vec<i64>> = Vec::new();
        while edges.len() < 200000 {
            let a = (next_random(&mut seed) * 32768 + next_random(&mut seed)) % n;
            let b = (next_random(&mut seed) * 32768 + next_random(&mut seed)) % n;
            if a != b {
                edges.push(vec![a, b]);
            }
        }
        graphs.push(edges);
    }
    let mut check: i64 = 0;
    for _ in 0..60 {
        let s = check % n;
        let d = (check / 7) % n;
        let ok = valid_path(n, &graphs[(check % 5) as usize], s, d);
        check = (check * 31 + if ok { 7 } else { 3 }) % 1000000007;
    }
    println!("60 calls: checksum {}", check);
}
