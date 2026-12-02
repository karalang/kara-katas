// LeetCode #2973: Find Number of Coins to Place in Tree Nodes -- the bench
// twin of coins.kara: each subtree keeps its two smallest and three
// largest costs, the nodes handled in reverse breadth-first order.

fn placed_coins(edges: &Vec<Vec<i64>>, cost: &Vec<i64>) -> Vec<i64> {
    let n = cost.len();
    let mut next: Vec<Vec<usize>> = vec![Vec::new(); n];
    for e in edges {
        next[e[0] as usize].push(e[1] as usize);
        next[e[1] as usize].push(e[0] as usize);
    }
    let mut order: Vec<usize> = vec![0];
    let mut parent: Vec<i64> = vec![-1; n];
    let mut at = 0;
    while at < order.len() {
        let u = order[at];
        at += 1;
        for &v in &next[u] {
            if v as i64 != parent[u] {
                parent[v] = u as i64;
                order.push(v);
            }
        }
    }
    let mut size: Vec<i64> = vec![1; n];
    let mut kept: Vec<Vec<i64>> = (0..n).map(|u| vec![cost[u]]).collect();
    let mut coins: Vec<i64> = vec![1; n];
    for &u in order.iter().rev() {
        let mut mine = kept[u].clone();
        mine.sort();
        if mine.len() > 5 {
            let l = mine.len();
            mine = vec![mine[0], mine[1], mine[l - 3], mine[l - 2], mine[l - 1]];
        }
        if size[u] >= 3 {
            let m = mine.len();
            let top = mine[m - 1] * mine[m - 2] * mine[m - 3];
            let low = mine[0] * mine[1] * mine[m - 1];
            coins[u] = top.max(low).max(0);
        }
        let p = parent[u];
        if p >= 0 {
            let p = p as usize;
            size[p] += size[u];
            kept[p].extend(mine.iter().cloned());
        }
        kept[u] = mine;
    }
    coins
}

static mut SEED: i64 = 2973;

fn next_random() -> i64 {
    unsafe {
        SEED = (SEED * 1103515245 + 12345) % 2147483648;
        SEED / 65536
    }
}

fn tree(n: i64) -> Vec<Vec<i64>> {
    let mut edges: Vec<Vec<i64>> = Vec::new();
    for v in 1..n {
        let u = next_random() % v;
        if next_random() % 2 == 0 {
            edges.push(vec![u, v]);
        } else {
            edges.push(vec![v, u]);
        }
    }
    for i in (1..edges.len()).rev() {
        let j = (next_random() % (i as i64 + 1)) as usize;
        edges.swap(i, j);
    }
    edges
}

fn fold(coins: &Vec<i64>) -> i64 {
    let mut check = 0i64;
    for &c in coins {
        check = (check * 31 + c % 1000000007 + 1000000007) % 1000000007;
    }
    check
}

fn main() {
    let (count, n, rounds) = (20, 20000i64, 10i64);
    let mut cases: Vec<(Vec<Vec<i64>>, Vec<i64>)> = Vec::new();
    for _ in 0..count {
        let edges = tree(n);
        let cost: Vec<i64> = (0..n).map(|_| next_random() % 20001 - 10000).collect();
        cases.push((edges, cost));
    }
    let mut check = 0i64;
    for round in 0..rounds {
        for (edges, cost) in &cases {
            check = (check * 31 + fold(&placed_coins(edges, cost)) + round) % 1000000007;
        }
    }
    println!("{} trees of {} nodes, {} rounds: checksum {}", count, n, rounds, check);
}
