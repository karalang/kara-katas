// LeetCode #3108 bench -- the ★ arm: union-find with path
// halving joins the components and keeps each root's AND of its edges;
// nodes apart answer -1.

fn find(parent: &mut [usize], x: usize) -> usize {
    let mut x = x;
    while parent[x] != x {
        parent[x] = parent[parent[x]];
        x = parent[x];
    }
    x
}

fn minimum_cost(n: usize, edges: &[[i64; 3]], query: &[[usize; 2]]) -> Vec<i64> {
    let mut parent: Vec<usize> = (0..n).collect();
    let mut cost: Vec<i64> = vec![-1; n];
    for e in edges {
        let a = find(&mut parent, e[0] as usize);
        let b = find(&mut parent, e[1] as usize);
        let joined = cost[a] & cost[b] & e[2];
        parent[a] = b;
        cost[b] = joined;
    }
    query
        .iter()
        .map(|q| {
            if q[0] == q[1] {
                return 0;
            }
            let a = find(&mut parent, q[0]);
            let b = find(&mut parent, q[1]);
            if a == b { cost[a] } else { -1 }
        })
        .collect()
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn other_pair(n: i64, seed: &mut i64) -> [usize; 2] {
    let s = next_random(seed) % n;
    let t = (s + 1 + next_random(seed) % (n - 1)) % n;
    [s as usize, t as usize]
}

fn main() {
    let (count, n, m, q) = (10, 100000usize, 60000, 200000);
    let mut seed = 3108;
    let mut cases: Vec<(Vec<[i64; 3]>, Vec<[usize; 2]>)> = Vec::new();
    for _ in 0..count {
        // each weight all 30 low bits but one
        let edges: Vec<[i64; 3]> = (0..m)
            .map(|_| {
                let pair = other_pair(n as i64, &mut seed);
                [pair[0] as i64, pair[1] as i64, 1073741823 - (1i64 << (next_random(&mut seed) % 30))]
            })
            .collect();
        let query: Vec<[usize; 2]> = (0..q).map(|_| other_pair(n as i64, &mut seed)).collect();
        cases.push((edges, query));
    }
    let mut check: i64 = 0;
    for (edges, query) in &cases {
        for a in minimum_cost(n, edges, query) {
            check = (check * 31 + a + 1) % 1000000007;
        }
    }
    println!("{} graphs of {} nodes, {} edges, {} queries: checksum {}", count, n, m, q, check);
}
