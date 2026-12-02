// LeetCode #2594: Minimum Time to Repair Cars -- the ★ arm in Rust,
// benched: the same binary search with `i64::isqrt` and the same
// workload as repair.kara.

fn repairable(ranks: &[i64], t: i64) -> i64 {
    let mut done = 0;
    for &r in ranks.iter() {
        done += (t / r).isqrt();
    }
    done
}

fn repair_cars(ranks: &[i64], cars: i64) -> i64 {
    let best = *ranks.iter().min().unwrap();
    let mut lo = 1;
    let mut hi = best * cars * cars;
    while lo < hi {
        let mid = lo + (hi - lo) / 2;
        if repairable(ranks, mid) >= cars {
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
    let mut seed = 2594;
    let mut teams: Vec<Vec<i64>> = Vec::new();
    for _ in 0..4 {
        teams.push((0..10000).map(|_| next_random(&mut seed) % 100 + 1).collect());
    }
    let count = teams.len();
    let mut check: i64 = 0;
    for pass in 0..20i64 {
        for t in 0..count {
            let at = (next_random(&mut seed) % 10000) as usize;
            teams[t][at] = next_random(&mut seed) % 100 + 1;
        }
        let start = (check % count as i64) as usize;
        for i in 0..count {
            check = (check * 31 + repair_cars(&teams[(start + i) % count], 1000000) + pass) % 1000000007;
        }
    }
    println!("20 passes over 4 teams of 10000 mechanics, 10^6 cars: checksum {}", check);
}
