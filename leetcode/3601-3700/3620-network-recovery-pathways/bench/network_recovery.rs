// Bench for LeetCode #3620: the star
// arm on 20 queries, each a DAG of n
// = 50000 nodes (the constraint
// ceiling) and m = 100000 edges (the
// constraint ceiling) generated in
// the loop from the LCG seeded 3620
// -- state = (state * 1103515245 +
// 12345) % 2147483648, draw = state /
// 65536 -- continuing across queries.
// A draw is only 15 bits, so node
// indices and costs use a wide draw,
// draw * 32768 + draw. Per query:
// each intermediate node is offline
// when draw % 10 == 0; the chain
// edges i -> i + 1 for i in 0..n-2
// with cost wide % 10^9; then random
// forward edges u -> v (u = wide % (n
// - 1), v = u + 1 + wide % (n - 1 -
// u), cost wide % 10^9) until there
// are 100000 edges. The budget is
// fixed at k = 10^12. Generation is
// inside the timed region for every
// implementation. The sink folds
// every answer as check = (check *
// 131 + ans) % 1000000007 (modulus
// added back for a -1 answer) and
// prints "20 cases: checksum N".

fn valid(edges: &[[i64; 3]],
         online: &[bool], k: i64) -> bool {
    let n = online.len() as i64;
    if n < 2 || k < 0 || !online[0]
        || !online[(n - 1) as usize]
    {
        return false;
    }
    let mut adj: Vec<Vec<i64>> =
        vec![Vec::new(); n as usize];
    let mut indeg: Vec<i64> =
        vec![0; n as usize];
    for e in edges {
        let (u, v, c) = (e[0], e[1], e[2]);
        if u < 0 || u >= n || v < 0 || v >= n
            || u == v || c < 0
        {
            return false;
        }
        adj[u as usize].push(v);
        indeg[v as usize] += 1;
    }
    let mut stack: Vec<i64> = Vec::new();
    for i in 0..n {
        if indeg[i as usize] == 0 {
            stack.push(i);
        }
    }
    let mut seen: i64 = 0;
    while let Some(u) = stack.pop() {
        seen += 1;
        for v in &adj[u as usize] {
            indeg[*v as usize] -= 1;
            if indeg[*v as usize] == 0 {
                stack.push(*v);
            }
        }
    }
    seen == n
}

fn feasible(adj: &[Vec<(i64, i64)>],
            topo: &[i64], x: i64,
            k: i64) -> bool {
    let n = topo.len();
    let inf: i64 = 4000000000000000000;
    let mut dist: Vec<i64> = vec![inf; n];
    dist[0] = 0;
    for u in topo {
        let du = dist[*u as usize];
        if du <= k {
            for e in &adj[*u as usize] {
                if e.1 >= x && e.1 <= k - du
                    && du + e.1
                        < dist[e.0 as usize]
                {
                    dist[e.0 as usize] = du + e.1;
                }
            }
        }
    }
    dist[n - 1] <= k
}

fn network_recovery(edges: &[[i64; 3]],
                    online: &[bool],
                    k: i64) -> i64 {
    if !valid(edges, online, k) {
        return -1;
    }
    let n = online.len();
    let mut adj: Vec<Vec<(i64, i64)>> =
        vec![Vec::new(); n];
    for e in edges {
        let (u, v, c) = (e[0], e[1], e[2]);
        let u_ok = u == 0 || online[u as usize];
        let v_ok = v as usize == n - 1
            || online[v as usize];
        if u_ok && v_ok {
            adj[u as usize].push((v, c));
        }
    }
    let mut indeg: Vec<i64> = vec![0; n];
    let mut costs: Vec<i64> = Vec::new();
    for u in 0..n {
        for e in &adj[u] {
            indeg[e.0 as usize] += 1;
            costs.push(e.1);
        }
    }
    let mut stack: Vec<i64> = Vec::new();
    for i in 0..n as i64 {
        if indeg[i as usize] == 0 {
            stack.push(i);
        }
    }
    let mut topo: Vec<i64> = Vec::new();
    while let Some(u) = stack.pop() {
        topo.push(u);
        for e in &adj[u as usize] {
            indeg[e.0 as usize] -= 1;
            if indeg[e.0 as usize] == 0 {
                stack.push(e.0);
            }
        }
    }
    costs.sort();
    costs.dedup();
    let mut lo: i64 = 0;
    let mut hi: i64 = costs.len() as i64 - 1;
    let mut ans: i64 = -1;
    while lo <= hi {
        let mid = (lo + hi) / 2;
        if feasible(&adj, &topo,
                    costs[mid as usize], k)
        {
            ans = costs[mid as usize];
            lo = mid + 1;
        } else {
            hi = mid - 1;
        }
    }
    ans
}

struct Lcg {
    seed: i64,
}

impl Lcg {
    fn next(&mut self) -> i64 {
        self.seed = (self.seed * 1103515245
            + 12345)
            % 2147483648;
        self.seed / 65536
    }

    fn wide(&mut self) -> i64 {
        self.next() * 32768 + self.next()
    }
}

fn main() {
    let mut rng = Lcg { seed: 3620 };
    let mut check: i64 = 0;
    for _q in 0..20 {
        let mut online: Vec<bool> = vec![true];
        for _i in 1..49999 {
            online.push(rng.next() % 10 != 0);
        }
        online.push(true);
        let mut edges: Vec<[i64; 3]> =
            Vec::new();
        for i in 0..49999i64 {
            let c = rng.wide() % 1000000000;
            edges.push([i, i + 1, c]);
        }
        while edges.len() < 100000 {
            let u = rng.wide() % 49999;
            let v = u + 1
                + rng.wide() % (49999 - u);
            let c = rng.wide() % 1000000000;
            edges.push([u, v, c]);
        }
        let ans = network_recovery(
            &edges, &online, 1000000000000);
        check = ((check * 131 + ans)
            % 1000000007
            + 1000000007)
            % 1000000007;
    }
    println!("20 cases: checksum {}", check);
}
