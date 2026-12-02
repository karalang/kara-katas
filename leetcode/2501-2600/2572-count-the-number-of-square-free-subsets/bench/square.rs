// LeetCode #2572: Count the Number of Square-Free Subsets -- the ★ arm's
// subsets counted by prime mask, benched; mirrors square.kara.

const MOD: i64 = 1000000007;
const PRIMES: [i64; 10] = [2, 3, 5, 7, 11, 13, 17, 19, 23, 29];

fn prime_mask(x: i64) -> Option<usize> {
    let mut mask = 0;
    for (i, &p) in PRIMES.iter().enumerate() {
        if x % (p * p) == 0 {
            return None;
        }
        if x % p == 0 {
            mask |= 1 << i;
        }
    }
    Some(mask)
}

fn square_free_subsets(nums: &[i64]) -> i64 {
    let mut ways = vec![0i64; 1 << 10];
    ways[0] = 1;
    for &x in nums {
        if let Some(m) = prime_mask(x) {
            for mask in (0..1usize << 10).rev() {
                if mask & m == 0 {
                    ways[mask | m] = (ways[mask | m] + ways[mask]) % MOD;
                }
            }
        }
    }
    (ways.iter().sum::<i64>() - 1) % MOD
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn main() {
    let mut seed = 2572;
    let mut arrays: Vec<Vec<i64>> = Vec::new();
    for _ in 0..100 {
        arrays.push((0..1000).map(|_| next_random(&mut seed) % 30 + 1).collect());
    }
    let count = arrays.len();
    let mut check: i64 = 0;
    for pass in 0..10i64 {
        for a in 0..count {
            let at = (next_random(&mut seed) % 1000) as usize;
            arrays[a][at] = next_random(&mut seed) % 30 + 1;
        }
        let start = (check % count as i64) as usize;
        for i in 0..count {
            check = (check * 31 + square_free_subsets(&arrays[(start + i) % count]) + pass) % MOD;
        }
    }
    println!("10 passes over 100 arrays of 1000 numbers: checksum {}", check);
}
