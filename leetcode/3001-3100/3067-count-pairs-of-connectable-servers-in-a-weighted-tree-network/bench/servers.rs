// LeetCode #3067 -- the bench twin of servers.kara in Rust.

fn neighbours_of(edges: &[Vec<i64>]) -> Vec<Vec<(usize, i64)>> {
    let n = edges.len() + 1;
    let mut adj: Vec<Vec<(usize, i64)>> = vec![Vec::new(); n];
    for e in edges {
        adj[e[0] as usize].push((e[1] as usize, e[2]));
        adj[e[1] as usize].push((e[0] as usize, e[2]));
    }
    adj
}

fn count_pairs_of_connectable_servers(edges: &[Vec<i64>], signal_speed: i64) -> Vec<i64> {
    let adj = neighbours_of(edges);
    let n = adj.len();
    let mut answer = vec![0i64; n];
    let mut stack: Vec<(usize, usize, i64)> = Vec::new();
    for c in 0..n {
        let mut before = 0;
        for &(first, weight) in &adj[c] {
            let mut count = 0;
            stack.push((first, c, weight));
            while let Some((v, parent, dist)) = stack.pop() {
                if dist % signal_speed == 0 {
                    count += 1;
                }
                for &(next, w) in &adj[v] {
                    if next != parent {
                        stack.push((next, v, dist + w));
                    }
                }
            }
            answer[c] += before * count;
            before += count;
        }
    }
    answer
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn main() {
    let (count, size, rounds) = (20, 1000i64, 2i64);
    let mut seed = 3067;
    let mut trees: Vec<Vec<Vec<i64>>> = Vec::new();
    for _ in 0..count {
        let mut edges: Vec<Vec<i64>> = Vec::new();
        for v in 1..size {
            let u = next_random(&mut seed) % v;
            let w = 1 + next_random(&mut seed) % 1000;
            edges.push(vec![u, v, w]);
        }
        trees.push(edges);
    }
    let mut check: i64 = 0;
    for round in 0..rounds {
        for edges in trees.iter() {
            for x in count_pairs_of_connectable_servers(edges, 2 + round) {
                check = (check * 31 + x) % 1000000007;
            }
        }
    }
    println!("{} trees of {} servers, {} rounds: checksum {}", count, size, rounds, check);
}
