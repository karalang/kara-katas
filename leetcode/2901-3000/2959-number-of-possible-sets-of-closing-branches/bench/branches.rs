// LeetCode #2959: Number of Possible Sets of Closing Branches -- Rust
// mirror of branches.kara (★): every set of branches kept, as a bitmask,
// and Floyd-Warshall over the roads between kept branches.

fn number_of_sets(n: usize, max_distance: i64, roads: &[[i64; 3]]) -> i64 {
    let far = i64::MAX / 4;
    let mut count = 0;
    for mask in 0..(1usize << n) {
        let kept = |b: usize| (mask >> b) & 1 == 1;
        let mut dist = vec![vec![far; n]; n];
        for b in 0..n {
            dist[b][b] = 0;
        }
        for road in roads {
            let (u, v, w) = (road[0] as usize, road[1] as usize, road[2]);
            if kept(u) && kept(v) && w < dist[u][v] {
                dist[u][v] = w;
                dist[v][u] = w;
            }
        }
        for via in 0..n {
            if !kept(via) {
                continue;
            }
            for i in 0..n {
                for j in 0..n {
                    if dist[i][via] + dist[via][j] < dist[i][j] {
                        dist[i][j] = dist[i][via] + dist[via][j];
                    }
                }
            }
        }
        let mut fits = true;
        for i in 0..n {
            for j in 0..n {
                if kept(i) && kept(j) && dist[i][j] > max_distance {
                    fits = false;
                }
            }
        }
        if fits {
            count += 1;
        }
    }
    count
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn main() {
    let (count, rounds) = (100, 2i64);
    let mut seed = 2959i64;
    let mut cases: Vec<(i64, Vec<[i64; 3]>)> = Vec::new();
    for _ in 0..count {
        let roads: Vec<[i64; 3]> = (0..30)
            .map(|_| {
                let u = next_random(&mut seed) % 10;
                let v = (u + 1 + next_random(&mut seed) % 9) % 10;
                [u, v, 1 + next_random(&mut seed) % 1000]
            })
            .collect();
        let limit = next_random(&mut seed) % 3001;
        cases.push((limit, roads));
    }
    let mut check = 0i64;
    for round in 0..rounds {
        for (limit, roads) in &cases {
            check = (check * 31 + number_of_sets(10, *limit, roads) + round) % 1000000007;
        }
    }
    println!("{count} networks of 10 branches, {rounds} rounds: checksum {check}");
}
