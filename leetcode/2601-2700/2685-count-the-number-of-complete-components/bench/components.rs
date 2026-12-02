// LeetCode #2685: Count the Number of Complete Components -- benchmark.
// The ★ arm's union-find: each root counts its component's vertices and
// edges. The same workload as components.kara, components.c,
// go-seq/main.go and components.py.

fn find(parent: &mut [i64], v: i64) -> i64 {
    let mut v = v;
    while parent[v as usize] != v {
        parent[v as usize] = parent[parent[v as usize] as usize];
        v = parent[v as usize];
    }
    v
}

fn count_complete_components(n: i64, edges: &[Vec<i64>]) -> i64 {
    let mut parent: Vec<i64> = (0..n).collect();
    for e in edges {
        let a = find(&mut parent, e[0]);
        let b = find(&mut parent, e[1]);
        if a != b {
            parent[a as usize] = b;
        }
    }
    let mut vertices = vec![0i64; n as usize];
    let mut links = vec![0i64; n as usize];
    for v in 0..n {
        let r = find(&mut parent, v);
        vertices[r as usize] += 1;
    }
    for e in edges {
        let r = find(&mut parent, e[0]);
        links[r as usize] += 1;
    }
    let mut complete = 0;
    for v in 0..n as usize {
        if vertices[v] > 0 && links[v] == vertices[v] * (vertices[v] - 1) / 2 {
            complete += 1;
        }
    }
    complete
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn main() {
    let n = 100000i64;
    let mut seed = 2685i64;
    let mut pairs: Vec<(i64, i64)> = Vec::new();
    let mut start = 0;
    while start < n {
        let size = (next_random(&mut seed) % 5 + 1).min(n - start);
        for a in start..start + size {
            for b in a + 1..start + size {
                pairs.push((a, b));
            }
        }
        start += size;
    }
    let mut present: Vec<bool> = pairs.iter().map(|_| next_random(&mut seed) % 10 < 9).collect();
    let mut check = 0i64;
    for pass in 0..60 {
        for _ in 0..2000 {
            let k = (next_random(&mut seed) % pairs.len() as i64) as usize;
            present[k] = !present[k];
        }
        let mut edges: Vec<Vec<i64>> = Vec::new();
        for k in 0..pairs.len() {
            if present[k] {
                let (a, b) = pairs[k];
                edges.push(vec![a, b]);
            }
        }
        check = (check * 1009 + count_complete_components(n, &edges) + pass) % 1000000007;
    }
    println!("60 passes over {} vertices in {} possible edges: checksum {}", n, pairs.len(), check);
}
