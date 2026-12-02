// LeetCode #3007: Maximum Number That Sum of the Prices Is Less Than or
// Equal to K -- the bench twin of cheap.kara: the prices of 1 to n summed
// bit by bit, and a binary search for the largest n within k.

fn accumulated(n: i64, x: i64) -> i64 {
    let mut total = 0;
    let mut j = x - 1;
    while j < 60 && (1i64 << j) <= n {
        let cycle = 1i64 << (j + 1);
        let half = 1i64 << j;
        total += (n + 1) / cycle * half + ((n + 1) % cycle - half).max(0);
        j += x;
    }
    total
}

fn find_maximum_number(k: i64, x: i64) -> i64 {
    let mut lo = 0i64;
    let mut hi = 1i64 << 56;
    while lo < hi {
        let mid = lo + (hi - lo + 1) / 2;
        if accumulated(mid, x) <= k {
            lo = mid;
        } else {
            hi = mid - 1;
        }
    }
    lo
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn main() {
    let (count, rounds) = (50000i64, 2i64);
    let mut seed = 3007;
    let mut cases: Vec<(i64, i64)> = Vec::new();
    for _ in 0..count {
        let mut k = 0i64;
        for _ in 0..15 {
            k = k * 10 + next_random(&mut seed) % 10;
        }
        let x = 1 + next_random(&mut seed) % 8;
        cases.push((k.max(1), x));
    }
    let mut check = 0;
    for round in 0..rounds {
        for &(k, x) in &cases {
            check = (check * 31 + find_maximum_number(k, x) % 1000000007 + round) % 1000000007;
        }
    }
    println!("{} cases of 15 digits, {} rounds: checksum {}", count, rounds, check);
}
