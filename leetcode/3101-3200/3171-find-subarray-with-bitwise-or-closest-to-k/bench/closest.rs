// Mirror of closest.kara's bench (the ★ arm).

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn value(top: i64, seed: &mut i64) -> i64 {
    let hi = next_random(seed);
    let lo = next_random(seed);
    1 + (hi * 32768 + lo) % top
}

fn minimum_difference(nums: &[i64], k: i64) -> i64 {
    let mut ending: Vec<i64> = Vec::new();
    let mut best = i64::MAX;
    for &x in nums {
        let mut next: Vec<i64> = vec![x];
        for &v in ending.iter() {
            let joined = v | x;
            if joined != next[next.len() - 1] {
                next.push(joined);
            }
        }
        for &v in next.iter() {
            best = best.min((k - v).abs());
        }
        ending = next;
    }
    best
}

fn main() {
    let mut seed: i64 = 3171;
    let mut cases: Vec<(Vec<i64>, i64)> = Vec::new();
    for c in 0..16 {
        let nums: Vec<i64> = if c % 2 == 0 {
            (0..100000).map(|_| value(1000000000, &mut seed)).collect()
        } else {
            (0..100000).map(|_| 1i64 << (next_random(&mut seed) % 30)).collect()
        };
        let k = value(1000000000, &mut seed);
        cases.push((nums, k));
    }
    let mut total: i64 = 0;
    let mut check: i64 = 0;
    for (nums, k) in cases.iter() {
        let gap = minimum_difference(nums, *k);
        total += gap;
        check = (check * 31 + gap) % 1000000007;
    }
    println!("16 arrays of 100000 values: gaps sum {}, checksum {}", total, check);
}
