// Mirror of diameter.kara (the ★ arm) and its bench.

fn farthest(adjacent: &[Vec<i64>], start: i64) -> (i64, i64) {
    let mut distance: Vec<i64> = vec![-1; adjacent.len()];
    distance[start as usize] = 0;
    let mut queue: Vec<i64> = vec![start];
    let mut head = 0;
    let mut best = (start, 0);
    while head < queue.len() {
        let node = queue[head];
        head += 1;
        if distance[node as usize] > best.1 {
            best = (node, distance[node as usize]);
        }
        for &next in adjacent[node as usize].iter() {
            if distance[next as usize] < 0 {
                distance[next as usize] = distance[node as usize] + 1;
                queue.push(next);
            }
        }
    }
    best
}

fn diameter(edges: &[(i64, i64)]) -> i64 {
    let mut adjacent: Vec<Vec<i64>> = vec![Vec::new(); edges.len() + 1];
    for &(a, b) in edges.iter() {
        adjacent[a as usize].push(b);
        adjacent[b as usize].push(a);
    }
    let (end, _) = farthest(&adjacent, 0);
    farthest(&adjacent, end).1
}

fn minimum_diameter_after_merge(edges1: &[(i64, i64)], edges2: &[(i64, i64)]) -> i64 {
    let d1 = diameter(edges1);
    let d2 = diameter(edges2);
    d1.max(d2).max((d1 + 1) / 2 + (d2 + 1) / 2 + 1)
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn main() {
    let mut seed = 3203;
    let mut pairs: Vec<(Vec<(i64, i64)>, Vec<(i64, i64)>)> = Vec::new();
    for reach in [10i64, 100, 1000, 100000] {
        let e1: Vec<(i64, i64)> = (1..100000i64).map(|i| (i - 1 - next_random(&mut seed) % i.min(reach), i)).collect();
        let e2: Vec<(i64, i64)> = (1..100000i64).map(|i| (i - 1 - next_random(&mut seed) % i.min(reach), i)).collect();
        pairs.push((e1, e2));
    }
    let mut total: i64 = 0;
    let mut check: i64 = 0;
    for _ in 0..5 {
        for (e1, e2) in pairs.iter() {
            let d = minimum_diameter_after_merge(e1, e2);
            total += d;
            check = (check * 31 + d) % 1000000007;
        }
    }
    println!("4 pairs of trees of 100000 nodes, 5 rounds: diameter sum {}, checksum {}", total, check);
}
