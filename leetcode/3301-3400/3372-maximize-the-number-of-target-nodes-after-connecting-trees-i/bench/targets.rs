// LeetCode #3372 -- the bench in Rust, the ★ arm: a breadth-first walk from
// every node of each tree counts the nodes within reach; a node of the
// first tree, joined by one new edge to the best node of the second, gains
// that node's count within k - 1, the same for every node of the first tree.

fn adjacency(edges: &Vec<Vec<i64>>) -> Vec<Vec<i64>> {
    let mut near: Vec<Vec<i64>> = vec![Vec::new(); edges.len() + 1];
    for e in edges.iter() {
        near[e[0] as usize].push(e[1]);
        near[e[1] as usize].push(e[0]);
    }
    near
}

fn within(near: &Vec<Vec<i64>>, start: i64, reach: i64) -> i64 {
    if reach < 0 {
        return 0;
    }
    let mut dist: Vec<i64> = vec![-1; near.len()];
    dist[start as usize] = 0;
    let mut queue: Vec<i64> = vec![start];
    let mut head = 0;
    while head < queue.len() {
        let u = queue[head] as usize;
        head += 1;
        if dist[u] == reach {
            continue;
        }
        for &v in near[u].iter() {
            if dist[v as usize] < 0 {
                dist[v as usize] = dist[u] + 1;
                queue.push(v);
            }
        }
    }
    queue.len() as i64
}

fn max_target_nodes(edges1: &Vec<Vec<i64>>, edges2: &Vec<Vec<i64>>, k: i64) -> Vec<i64> {
    let first = adjacency(edges1);
    let second = adjacency(edges2);
    let best = (0..second.len()).map(|v| within(&second, v as i64, k - 1)).max().unwrap();
    (0..first.len()).map(|u| within(&first, u as i64, k) + best).collect()
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn main() {
    // two random trees of 1000 nodes, the constraints' most, drawn once;
    // then 20 rounds, the r-th answering with k = 2 + r
    let mut seed: i64 = 3372;
    let n: i64 = 1000;
    let edges1: Vec<Vec<i64>> = (1..n).map(|i| vec![next_random(&mut seed) % i, i]).collect();
    let edges2: Vec<Vec<i64>> = (1..n).map(|i| vec![next_random(&mut seed) % i, i]).collect();
    let mut total: i64 = 0;
    let mut check: i64 = 0;
    for r in 0..20 {
        for &a in max_target_nodes(&edges1, &edges2, 2 + r).iter() {
            total += a;
            check = (check * 31 + a) % 1000000007;
        }
    }
    println!("20 rounds over 1000 and 1000 nodes: sum {}, checksum {}", total, check);
}
