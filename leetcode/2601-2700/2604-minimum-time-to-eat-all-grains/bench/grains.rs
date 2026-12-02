// LeetCode #2604: Minimum Time to Eat All Grains -- the ★ arm in Rust,
// benched: the same binary search and greedy sweep, and the same workload
// as grains.kara.

fn every_grain_eaten(hens: &[i64], grains: &[i64], t: i64) -> bool {
    let mut j = 0;
    for &h in hens {
        if j == grains.len() {
            break;
        }
        let mut reach = h + t;
        if grains[j] < h {
            let d = h - grains[j];
            if d > t {
                return false;
            }
            reach = (h + t - 2 * d).max(h + (t - d) / 2);
        }
        while j < grains.len() && grains[j] <= reach {
            j += 1;
        }
    }
    j == grains.len()
}

fn minimum_time(hens: &[i64], grains: &[i64]) -> i64 {
    let mut hens = hens.to_vec();
    let mut grains = grains.to_vec();
    hens.sort();
    grains.sort();
    let mut lo = 0;
    let mut hi = (hens[0] - grains[0]).abs() + grains[grains.len() - 1] - grains[0];
    while lo < hi {
        let mid = (lo + hi) / 2;
        if every_grain_eaten(&hens, &grains, mid) {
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

fn wide(seed: &mut i64) -> i64 {
    let hi = next_random(seed);
    hi * 32768 + next_random(seed)
}

fn main() {
    let mut seed = 2604i64;
    let mut hens: Vec<i64> = (0..20000).map(|_| wide(&mut seed) % 1000000001).collect();
    let mut grains: Vec<i64> = (0..20000).map(|_| wide(&mut seed) % 1000000001).collect();
    let mut check = 0i64;
    for pass in 0..60 {
        for _ in 0..10 {
            let i = (wide(&mut seed) % 20000) as usize;
            hens[i] = wide(&mut seed) % 1000000001;
            let j = (wide(&mut seed) % 20000) as usize;
            grains[j] = wide(&mut seed) % 1000000001;
        }
        check = (check * 31 + minimum_time(&hens, &grains) + pass) % 1000000007;
    }
    println!("60 passes over 20000 hens and 20000 grains: checksum {}", check);
}
