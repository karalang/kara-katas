// LeetCode #2464 bench -- Rust: the star arm (DP from the
// right with a prime-factor last-occurrence table) on 400
// random cases from the LCG: 1..1000 elements each, values
// 1..32768 (the LCG output range, shifted by one).

fn prime_factors(x: i64) -> Vec<i64> {
    let mut factors: Vec<i64> = Vec::new();
    let mut rest = x;
    let mut d = 2;
    while d * d <= rest {
        if rest % d == 0 {
            factors.push(d);
            while rest % d == 0 {
                rest /= d;
            }
        }
        if d == 2 {
            d = 3;
        } else {
            d += 2;
        }
    }
    if rest > 1 {
        factors.push(rest);
    }
    factors
}

fn valid_subarray_split(nums: &[i64]) -> i64 {
    let n = nums.len() as i64;
    if n == 0 {
        return 0;
    }
    let max_v = *nums.iter().max().unwrap();
    let inf = n + 1;
    let mut best_for_prime: Vec<i64> = vec![inf; (max_v + 1) as usize];
    let mut f: Vec<i64> = vec![inf; (n + 1) as usize];
    f[n as usize] = 0;
    let mut i = n;
    while i > 0 {
        i -= 1;
        let factors = prime_factors(nums[i as usize]);
        let mut rest_best = inf;
        if nums[i as usize] > 1 {
            rest_best = f[(i + 1) as usize];
        }
        for &p in &factors {
            if best_for_prime[p as usize] < rest_best {
                rest_best = best_for_prime[p as usize];
            }
        }
        if rest_best <= n {
            f[i as usize] = rest_best + 1;
        }
        for &p in &factors {
            if f[(i + 1) as usize] < best_for_prime[p as usize] {
                best_for_prime[p as usize] = f[(i + 1) as usize];
            }
        }
    }
    if f[0] > n {
        -1
    } else {
        f[0]
    }
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn main() {
    let mut seed: i64 = 2464;
    let mut check: i64 = 0;
    for _ in 0..400 {
        let n = 1 + next_random(&mut seed) % 1000;
        let mut nums: Vec<i64> = Vec::new();
        for _ in 0..n {
            nums.push(1 + next_random(&mut seed));
        }
        let got = valid_subarray_split(&nums);
        check = (check * 131 + got + 2) % 1000000007;
    }
    println!("400 random cases: checksum {}", check);
}
