// LeetCode #3249 -- the tree is walked from node 0 in breadth-first
// order, keeping each node's parent; read back to front, that order
// has every child before its parent, so subtree sizes add up in one
// pass. A node is good when all its children's subtrees have the same
// size: each node keeps the size of its first child seen, and a child
// of another size marks the parent bad. O(n)

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn count_good_nodes(edges: &[Vec<i64>]) -> i64 {
    let n = edges.len() + 1;
    let mut adjacent: Vec<Vec<i64>> = vec![Vec::new(); n];
    for e in edges {
        adjacent[e[0] as usize].push(e[1]);
        adjacent[e[1] as usize].push(e[0]);
    }
    let mut parent: Vec<i64> = vec![-1; n];
    let mut order: Vec<i64> = vec![0];
    let mut head = 0;
    while head < order.len() {
        let u = order[head] as usize;
        head += 1;
        for &v in &adjacent[u] {
            if v != parent[u] {
                parent[v as usize] = u as i64;
                order.push(v);
            }
        }
    }
    let mut size: Vec<i64> = vec![1; n];
    // the size of each node's first child seen, 0 for none yet
    let mut first: Vec<i64> = vec![0; n];
    let mut good: Vec<bool> = vec![true; n];
    for &u in order.iter().rev() {
        let p = parent[u as usize];
        if p >= 0 {
            let (p, u) = (p as usize, u as usize);
            size[p] += size[u];
            if first[p] == 0 {
                first[p] = size[u];
            } else if first[p] != size[u] {
                good[p] = false;
            }
        }
    }
    good.iter().filter(|&&g| g).count() as i64
}

fn random_tree(n: i64, seed: &mut i64) -> Vec<Vec<i64>> {
    // each node from 1 on hangs from a random earlier one; each edge
    // written either way round, and the edges shuffled
    let mut edges: Vec<Vec<i64>> = Vec::new();
    for i in 1..n {
        let p = next_random(seed) % i;
        if next_random(seed) % 2 == 0 {
            edges.push(vec![p, i]);
        } else {
            edges.push(vec![i, p]);
        }
    }
    for i in (1..edges.len()).rev() {
        let j = (next_random(seed) % (i as i64 + 1)) as usize;
        edges.swap(i, j);
    }
    edges
}

fn main() {
    // 12 random trees of 100000 nodes, the constraints' most, each node
    // hung from a random earlier one, all drawn before any is counted
    let mut seed = 3249;
    let trees: Vec<Vec<Vec<i64>>> = (0..12).map(|_| random_tree(100000, &mut seed)).collect();
    let mut total = 0i64;
    let mut check = 0i64;
    for edges in &trees {
        let good = count_good_nodes(edges);
        total += good;
        check = (check * 31 + good) % 1000000007;
    }
    println!("12 random trees of 100000 nodes: good sum {}, checksum {}", total, check);
}
