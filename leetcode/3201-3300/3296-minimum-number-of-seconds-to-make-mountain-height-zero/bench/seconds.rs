// LeetCode #3296 -- the bench, in Rust, the same as seconds.kara: within T
// seconds a worker with time t lowers the mountain by (isqrt(8 T / t +
// 1) - 1) / 2, and the fewest seconds is the smallest T whose total
// reaches the height, by binary search on T.

fn isqrt(v: i64) -> i64 {
    let mut r = (v as f64).sqrt() as i64;
    while r * r > v {
        r -= 1;
    }
    while (r + 1) * (r + 1) <= v {
        r += 1;
    }
    r
}

fn min_number_of_seconds(mountain_height: i64, worker_times: &Vec<i64>) -> i64 {
    let fastest = *worker_times.iter().min().unwrap();
    let mut low = 1i64;
    let mut high = fastest * mountain_height * (mountain_height + 1) / 2;
    while low < high {
        let middle = low + (high - low) / 2;
        let mut lowered = 0i64;
        for &t in worker_times.iter() {
            lowered += (isqrt(8 * (middle / t) + 1) - 1) / 2;
            if lowered >= mountain_height {
                break;
            }
        }
        if lowered >= mountain_height {
            high = middle;
        } else {
            low = middle + 1;
        }
    }
    low
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn main() {
    // 140 cases of a mountain of 100000 and 10000 workers, the
    // constraints' most, with times up to 10^6, all drawn before any is
    // answered
    let mut seed = 3296i64;
    let mut cases: Vec<Vec<i64>> = Vec::new();
    for _ in 0..140 {
        let times: Vec<i64> = (0..10000)
            .map(|_| {
                let high = next_random(&mut seed);
                let low = next_random(&mut seed);
                1 + (high * 32768 + low) % 1000000
            })
            .collect();
        cases.push(times);
    }
    let mut total = 0i64;
    let mut check = 0i64;
    for times in cases.iter() {
        let seconds = min_number_of_seconds(100000, times);
        total += seconds;
        check = (check * 31 + seconds) % 1000000007;
    }
    println!("140 cases of 10000 workers: second sum {}, checksum {}", total, check);
}
