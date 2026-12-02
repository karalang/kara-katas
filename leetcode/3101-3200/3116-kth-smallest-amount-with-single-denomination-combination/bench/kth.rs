// LeetCode #3116 bench -- the ★ arm: binary search on the amount, the
// reachable amounts up to x counted by inclusion-exclusion over the
// subsets of denominations, each subset's lcm built from the subset
// without its lowest bit.

fn gcd(a: i64, b: i64) -> i64 {
    if b == 0 { a } else { gcd(b, a % b) }
}

fn find_kth_smallest(coins: &[i64], k: i64) -> i64 {
    let m = coins.len();
    let mut lcm = vec![1i64; 1 << m];
    let mut sign = vec![-1i64; 1 << m];
    for mask in 1..(1usize << m) {
        let low = mask & mask.wrapping_neg();
        let rest = mask ^ low;
        let c = coins[low.trailing_zeros() as usize];
        lcm[mask] = lcm[rest] / gcd(lcm[rest], c) * c;
        sign[mask] = -sign[rest];
    }
    let reach = |x: i64| -> i64 { (1..(1usize << m)).map(|mask| sign[mask] * (x / lcm[mask])).sum() };
    let mut low = 1;
    let mut high = coins.iter().min().unwrap() * k;
    while low < high {
        let middle = low + (high - low) / 2;
        if reach(middle) >= k {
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
    let (count, m) = (6000, 8);
    let mut seed = 3116;
    // 8 different denominations from 1 to 25, k up to 2 * 10^9
    let mut cases: Vec<(Vec<i64>, i64)> = Vec::new();
    for _ in 0..count {
        let mut coins: Vec<i64> = Vec::new();
        while coins.len() < m {
            let c = 1 + next_random(&mut seed) % 25;
            if !coins.contains(&c) {
                coins.push(c);
            }
        }
        let high = next_random(&mut seed);
        let low = next_random(&mut seed);
        let k = 1 + (high * 65536 + low) % 2000000000;
        cases.push((coins, k));
    }
    let mut check = 0;
    for (coins, k) in &cases {
        check = (check * 31 + find_kth_smallest(coins, *k)) % 1000000007;
    }
    println!("{} sets of {} denominations: checksum {}", count, m, check);
}
