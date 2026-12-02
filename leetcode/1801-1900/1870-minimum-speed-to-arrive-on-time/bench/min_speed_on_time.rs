// LeetCode #1870: Minimum Speed to Arrive on Time -- the bench in Rust: the
// same ★ algorithm and workload as min_speed_on_time.kara.

fn hours_at(dist: &[i64], speed: i64) -> f64 {
    let n = dist.len();
    let mut whole = 0;
    for d in &dist[..n - 1] {
        whole += (d + speed - 1) / speed;
    }
    whole as f64 + dist[n - 1] as f64 / speed as f64
}

fn min_speed_on_time(dist: &[i64], hour: f64) -> i64 {
    let mut lo = 1;
    let mut hi = 10000000;
    if hours_at(dist, hi) > hour {
        return -1;
    }
    while lo < hi {
        let mid = (lo + hi) / 2;
        if hours_at(dist, mid) <= hour {
            hi = mid;
        } else {
            lo = mid + 1;
        }
    }
    lo
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn main() {
    let mut seed = 1870;
    let mut lists: Vec<Vec<i64>> = Vec::new();
    for _ in 0..200 {
        let dist: Vec<i64> = (0..1000).map(|_| 1 + next_random(&mut seed) % 100000).collect();
        lists.push(dist);
    }
    let mut check: i64 = 0;
    for call in 0..10000i64 {
        let r = check * 7 + call;
        let hundredths = 99901 + r % 200000;
        let speed = min_speed_on_time(&lists[(r % 200) as usize], hundredths as f64 / 100.0);
        check = (check * 31 + speed + 1) % 1000000007;
    }
    println!("10000 calls: checksum {check}");
}
