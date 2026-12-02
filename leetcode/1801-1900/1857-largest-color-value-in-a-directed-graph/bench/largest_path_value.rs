// LeetCode #1857: Largest Color Value in a Directed Graph -- the bench in
// Rust: the ★ arm over 20 calls on 10 graphs of 10^5 nodes of random colors
// and up to 10^5 random edges from a lower node to a higher, built once,
// each call's graph drawn from the checksum so far. Each call is handed a
// borrow of the graph, not a copy.
use std::collections::VecDeque;

fn largest_path_value(colors: &[u8], edges: &[Vec<i64>]) -> i64 {
    let n = colors.len();
    let mut next: Vec<Vec<usize>> = vec![Vec::new(); n];
    let mut indegree = vec![0i64; n];
    for e in edges {
        next[e[0] as usize].push(e[1] as usize);
        indegree[e[1] as usize] += 1;
    }
    let mut count = vec![vec![0i64; 26]; n];
    let mut queue: VecDeque<usize> = VecDeque::new();
    for v in 0..n {
        if indegree[v] == 0 {
            queue.push_back(v);
        }
    }
    let mut seen = 0;
    let mut best = 0;
    while let Some(v) = queue.pop_front() {
        seen += 1;
        let c = (colors[v] - b'a') as usize;
        count[v][c] += 1;
        best = best.max(count[v][c]);
        for i in 0..next[v].len() {
            let w = next[v][i];
            for k in 0..26 {
                count[w][k] = count[w][k].max(count[v][k]);
            }
            indegree[w] -= 1;
            if indegree[w] == 0 {
                queue.push_back(w);
            }
        }
    }
    if seen < n { -1 } else { best }
}

static mut SEED: i64 = 1857;

fn next_random() -> i64 {
    unsafe {
        SEED = (SEED * 1103515245 + 12345) % 2147483648;
        SEED / 65536
    }
}

fn wide_random() -> i64 {
    let high = next_random();
    high * 32768 + next_random()
}

fn main() {
    let n = 100000i64;
    let mut colors: Vec<Vec<u8>> = Vec::new();
    let mut graphs: Vec<Vec<Vec<i64>>> = Vec::new();
    for _ in 0..10 {
        colors.push((0..n).map(|_| (97 + next_random() % 26) as u8).collect());
        let mut edges = Vec::new();
        for _ in 0..n {
            let a = wide_random() % n;
            let b = wide_random() % n;
            if a < b {
                edges.push(vec![a, b]);
            } else if b < a {
                edges.push(vec![b, a]);
            }
        }
        graphs.push(edges);
    }
    let mut check = 0i64;
    for call in 0..20 {
        let g = ((check * 7 + call) % 10) as usize;
        check = (check * 31 + largest_path_value(&colors[g], &graphs[g])) % 1000000007;
    }
    println!("20 calls: checksum {}", check);
}
