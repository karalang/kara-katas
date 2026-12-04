// LeetCode #1489: Find Critical and Pseudo-Critical Edges in Minimum
// Spanning Tree -- the bench in Rust, mirroring the ★ arm: Kruskal's weight
// once, then once for each edge left out and once for each edge taken first.
use std::collections::HashSet;

struct Dsu {
    parent: Vec<usize>,
    parts: usize,
}

impl Dsu {
    fn new(n: usize) -> Dsu {
        Dsu { parent: (0..n).collect(), parts: n }
    }

    fn find(&mut self, x: usize) -> usize {
        let mut root = x;
        while self.parent[root] != root {
            root = self.parent[root];
        }
        let mut y = x;
        while self.parent[y] != root {
            let up = self.parent[y];
            self.parent[y] = root;
            y = up;
        }
        root
    }

    fn union(&mut self, a: usize, b: usize) -> bool {
        let ra = self.find(a);
        let rb = self.find(b);
        if ra == rb {
            return false;
        }
        self.parent[ra] = rb;
        self.parts -= 1;
        true
    }
}

fn tree_weight(n: usize, edges: &[Vec<i32>], order: &[usize], skip: Option<usize>, force: Option<usize>) -> Option<i64> {
    let mut dsu = Dsu::new(n);
    let mut total: i64 = 0;
    if let Some(f) = force {
        dsu.union(edges[f][0] as usize, edges[f][1] as usize);
        total += edges[f][2] as i64;
    }
    for &i in order {
        if Some(i) != skip && dsu.union(edges[i][0] as usize, edges[i][1] as usize) {
            total += edges[i][2] as i64;
        }
    }
    if dsu.parts == 1 { Some(total) } else { None }
}

fn find_critical_and_pseudo_critical_edges(n: i32, edges: &[Vec<i32>]) -> Vec<Vec<i32>> {
    let n = n as usize;
    let mut order: Vec<usize> = (0..edges.len()).collect();
    order.sort_by_key(|&i| edges[i][2]);
    let best = tree_weight(n, edges, &order, None, None);
    let mut critical = Vec::new();
    let mut pseudo = Vec::new();
    for i in 0..edges.len() {
        if tree_weight(n, edges, &order, Some(i), None) != best {
            critical.push(i as i32);
        } else if tree_weight(n, edges, &order, None, Some(i)) == best {
            pseudo.push(i as i32);
        }
    }
    vec![critical, pseudo]
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn main() {
    let mut seed = 1489i64;
    let n = 100i64;
    let mut edges: Vec<Vec<i32>> = Vec::new();
    let mut joined: HashSet<(i64, i64)> = HashSet::new();
    for v in 1..n {
        let u = next_random(&mut seed) % v;
        joined.insert((u, v));
        edges.push(vec![u as i32, v as i32, (1 + next_random(&mut seed) % 50) as i32]);
    }
    while edges.len() < 200 {
        let a = next_random(&mut seed) % n;
        let b = next_random(&mut seed) % n;
        let pair = if a < b { (a, b) } else { (b, a) };
        if a != b && !joined.contains(&pair) {
            joined.insert(pair);
            edges.push(vec![pair.0 as i32, pair.1 as i32, (1 + next_random(&mut seed) % 50) as i32]);
        }
    }
    let mut check: i64 = 0;
    for pass in 0..2000i64 {
        edges[((check + pass * 37) % 200) as usize][2] = (1 + (check + pass) % 50) as i32;
        let ans = find_critical_and_pseudo_critical_edges(n as i32, &edges);
        for list in &ans {
            check = (check * 31 + list.len() as i64 + 1) % 1000000007;
            for &e in list {
                check = (check * 31 + e as i64 + 1) % 1000000007;
            }
        }
    }
    println!("2000 passes over 200 edges: checksum {}", check);
}
