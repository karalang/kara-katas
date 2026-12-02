// LeetCode #1883: Minimum Skips to Arrive at Meeting On Time -- the bench in
// Rust: the same ★ algorithm and workload as min_skips.kara.

fn min_skips(dist: &[i64], speed: i64, hours_before: i64) -> i64 {
    let n = dist.len();
    let mut best: Vec<Vec<i64>> = vec![vec![i64::MAX; n + 1]; n + 1];
    best[0][0] = 0;
    for i in 0..n {
        for j in 0..i + 1 {
            if best[i][j] == i64::MAX {
                continue;
            }
            let arrive = best[i][j] + dist[i];
            let rested = if i + 1 == n { arrive } else { (arrive + speed - 1) / speed * speed };
            best[i + 1][j] = best[i + 1][j].min(rested);
            best[i + 1][j + 1] = best[i + 1][j + 1].min(arrive);
        }
    }
    for j in 0..n + 1 {
        if best[n][j] <= hours_before * speed {
            return j as i64;
        }
    }
    -1
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn main() {
    let mut seed = 1883;
    let mut cases: Vec<(Vec<i64>, i64, i64)> = Vec::new();
    for _ in 0..20 {
        let dist: Vec<i64> = (0..1000).map(|_| 1 + next_random(&mut seed) % 100000).collect();
        let speed = 1 + next_random(&mut seed) % 1000;
        let total: i64 = dist.iter().sum();
        let hours = total / speed + 1 + next_random(&mut seed) % 1000;
        cases.push((dist, speed, hours));
    }
    let mut check: i64 = 0;
    for call in 0..100i64 {
        let (dist, speed, hours) = &cases[((check * 7 + call) % 20) as usize];
        let r = min_skips(dist, *speed, *hours);
        check = (check * 31 + r + 2) % 1000000007;
    }
    println!("100 calls: checksum {check}");
}
