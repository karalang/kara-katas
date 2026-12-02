// LeetCode #1994: The Number of Good Subsets -- bench, the ★ arm in Rust

const MOD: i64 = 1_000_000_007;
const PRIMES: [i64; 10] = [2, 3, 5, 7, 11, 13, 17, 19, 23, 29];

fn prime_mask(v: i64) -> i64 {
    let mut mask = 0;
    let mut x = v;
    for i in 0..10 {
        let p = PRIMES[i];
        if x % p == 0 {
            x /= p;
            if x % p == 0 {
                return -1;
            }
            mask |= 1 << i;
        }
    }
    mask
}

fn number_of_good_subsets(nums: &[i64]) -> i64 {
    let mut count = vec![0i64; 31];
    for &x in nums {
        count[x as usize] += 1;
    }
    let mut ways = vec![0i64; 1024];
    ways[0] = 1;
    for v in 2..31 {
        let m = prime_mask(v as i64);
        if count[v] == 0 || m < 0 {
            continue;
        }
        let m = m as usize;
        for mask in (0..1024usize).rev() {
            if mask & m == 0 {
                ways[mask | m] = (ways[mask | m] + ways[mask] * count[v]) % MOD;
            }
        }
    }
    let mut total = 0;
    for mask in 1..1024 {
        total = (total + ways[mask]) % MOD;
    }
    for _ in 0..count[1] {
        total = total * 2 % MOD;
    }
    total
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn main() {
    let mut seed: i64 = 1994;
    let mut lists: Vec<Vec<i64>> = Vec::new();
    for _ in 0..10 {
        let nums: Vec<i64> = (0..20000).map(|_| 1 + next_random(&mut seed) % 30).collect();
        lists.push(nums);
    }
    let mut check: i64 = 0;
    for _ in 0..2000 {
        check = (check * 31 + number_of_good_subsets(&lists[(check % 10) as usize])) % 1000000007;
    }
    println!("2000 calls: checksum {}", check);
}
