// LeetCode #3373 -- the bench in Rust, the ★ arm: each tree split in two by
// the parity of a node's depth, coloured by a breadth-first walk from node
// 0 over a `VecDeque`; a node of the first tree has its own colour's count
// there plus the larger of the second tree's two counts.
use std::collections::VecDeque;

fn adjacency(edges: &Vec<Vec<i64>>) -> Vec<Vec<i64>> {
    let mut near: Vec<Vec<i64>> = vec![Vec::new(); edges.len() + 1];
    for e in edges.iter() {
        near[e[0] as usize].push(e[1]);
        near[e[1] as usize].push(e[0]);
    }
    near
}

fn colours(edges: &Vec<Vec<i64>>) -> (Vec<i64>, [i64; 2]) {
    let near = adjacency(edges);
    let mut colour: Vec<i64> = vec![-1; near.len()];
    let mut counts: [i64; 2] = [0, 0];
    colour[0] = 0;
    let mut queue: VecDeque<i64> = VecDeque::new();
    queue.push_back(0);
    while let Some(u) = queue.pop_front() {
        let u = u as usize;
        counts[colour[u] as usize] += 1;
        for &v in near[u].iter() {
            if colour[v as usize] < 0 {
                colour[v as usize] = 1 - colour[u];
                queue.push_back(v);
            }
        }
    }
    (colour, counts)
}

fn max_target_nodes(edges1: &Vec<Vec<i64>>, edges2: &Vec<Vec<i64>>) -> Vec<i64> {
    let (colour, counts) = colours(edges1);
    let (_, other) = colours(edges2);
    let best = std::cmp::max(other[0], other[1]);
    colour.iter().map(|&c| counts[c as usize] + best).collect()
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn random_tree(seed: &mut i64, n: i64) -> Vec<Vec<i64>> {
    // two draws a parent, since a draw is less than 32768
    (1..n)
        .map(|i| {
            let a = next_random(seed);
            let b = next_random(seed);
            vec![(a * 32768 + b) % i, i]
        })
        .collect()
}

fn main() {
    // two random trees of 10^5 nodes, the constraints' most, drawn once;
    // then 12 rounds, the r-th hanging one node of each tree from a new
    // parent and answering again
    let mut seed: i64 = 3373;
    let n: i64 = 100000;
    let mut edges1 = random_tree(&mut seed, n);
    let mut edges2 = random_tree(&mut seed, n);
    let mut total: i64 = 0;
    let mut check: i64 = 0;
    for r in 0..12i64 {
        let i = 1 + r * 7919 % (n - 1);
        edges1[(i - 1) as usize][0] = next_random(&mut seed) % i;
        edges2[(i - 1) as usize][0] = next_random(&mut seed) % i;
        for &a in max_target_nodes(&edges1, &edges2).iter() {
            total += a;
            check = (check * 31 + a) % 1000000007;
        }
    }
    println!("12 rounds over 100000 and 100000 nodes: sum {}, checksum {}", total, check);
}
