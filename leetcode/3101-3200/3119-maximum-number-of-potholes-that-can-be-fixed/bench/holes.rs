// LeetCode #3119 -- the ★ arm in Rust: the runs of potholes counted by
// length, then taken longest first while the money lasts.

fn max_potholes(road: &[u8], budget: i64) -> i64 {
    let n = road.len();
    let mut runs = vec![0i64; n + 1];
    let mut length = 0usize;
    for &c in road {
        if c == b'x' {
            length += 1;
        } else if length > 0 {
            runs[length] += 1;
            length = 0;
        }
    }
    if length > 0 {
        runs[length] += 1;
    }
    let mut left = budget;
    let mut fixed = 0i64;
    for k in (1..=n).rev() {
        let mut count = runs[k];
        while count > 0 && left > 1 {
            let take = (k as i64).min(left - 1);
            fixed += take;
            left -= take + 1;
            count -= 1;
        }
    }
    fixed
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn main() {
    let (count, n) = (10i64, 1000000i64);
    let mut seed = 3119i64;
    let roads: Vec<Vec<u8>> = (0..count)
        .map(|r| {
            let holes = 1 + r % 9;
            (0..n).map(|_| if next_random(&mut seed) % 10 < holes { b'x' } else { b'.' }).collect()
        })
        .collect();
    let mut check = 0i64;
    for road in &roads {
        for budget in [1000i64, 100000, 700000] {
            check = (check * 31 + max_potholes(road, budget)) % 1000000007;
        }
    }
    println!("{count} roads of {n} places at three budgets: checksum {check}");
}
