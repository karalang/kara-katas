// LeetCode #3241 -- a node is marked 1 after an odd neighbour reaches
// it, 2 after an even one, so the time to mark everything from a start
// is its longest path out, each node on it weighing 1 if odd and 2 if
// even, the start itself free. Rerooting: a sweep up the tree keeps
// each node's two best paths down through different children, and a
// sweep down hands every child the best path that leaves through its
// parent. O(n)

fn weight(v: usize) -> i64 {
    if v % 2 == 1 { 1 } else { 2 }
}

fn time_taken(edges: &[[usize; 2]]) -> Vec<i64> {
    let n = edges.len() + 1;
    let mut next_to: Vec<Vec<usize>> = vec![Vec::new(); n];
    for e in edges {
        next_to[e[0]].push(e[1]);
        next_to[e[1]].push(e[0]);
    }
    // a breadth-first order from node 0, parents before children
    let mut parent = vec![usize::MAX; n];
    let mut order: Vec<usize> = vec![0];
    let mut head = 0;
    while head < order.len() {
        let u = order[head];
        head += 1;
        for i in 0..next_to[u].len() {
            let v = next_to[u][i];
            if v != parent[u] {
                parent[v] = u;
                order.push(v);
            }
        }
    }
    // the best and second best paths down, and the child the best runs
    // through
    let mut best = vec![0i64; n];
    let mut second = vec![0i64; n];
    let mut through = vec![usize::MAX; n];
    for k in (1..n).rev() {
        let v = order[k];
        let p = parent[v];
        let path = weight(v) + best[v];
        if path > best[p] {
            second[p] = best[p];
            best[p] = path;
            through[p] = v;
        } else if path > second[p] {
            second[p] = path;
        }
    }
    // the best path leaving each node through its parent
    let mut up = vec![0i64; n];
    for k in 1..n {
        let v = order[k];
        let p = parent[v];
        let sideways = if through[p] == v { second[p] } else { best[p] };
        up[v] = weight(p) + up[p].max(sideways);
    }
    (0..n).map(|v| best[v].max(up[v])).collect()
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn random_tree(n: i64, reach: i64, seed: &mut i64) -> Vec<[usize; 2]> {
    // node v joined to one of the `reach` nodes before it, or any
    // before it when it has fewer
    (1..n).map(|v| [v as usize, (v - 1 - next_random(seed) % v.min(reach)) as usize]).collect()
}

fn fold(times: &[i64]) -> (i64, i64) {
    // the largest time, and a checksum of all of them in node order
    let mut check = 0i64;
    for &t in times {
        check = (check * 31 + t) % 1000000007;
    }
    (*times.iter().max().unwrap(), check)
}

fn main() {
    // 16 random trees of 100000 nodes, the constraints' most, each node
    // joined to one of the 1 to 1000 nodes before it; all drawn before
    // any is answered
    let mut seed = 3241i64;
    let mut trees: Vec<Vec<[usize; 2]>> = Vec::new();
    for _ in 0..16 {
        let reach = 1 + next_random(&mut seed) % 1000;
        trees.push(random_tree(100000, reach, &mut seed));
    }
    let mut total = 0i64;
    let mut check = 0i64;
    for edges in &trees {
        let (largest, folded) = fold(&time_taken(edges));
        total += largest;
        check = (check * 31 + folded) % 1000000007;
    }
    println!("16 trees of 100000 nodes: largest-time sum {}, checksum {}", total, check);
}
