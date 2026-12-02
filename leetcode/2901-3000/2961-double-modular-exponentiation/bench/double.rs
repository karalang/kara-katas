// LeetCode #2961: Double Modular Exponentiation -- Rust mirror of
// double.kara (★): ((a^b % 10)^c) % m by two square-and-multiply powers.

fn power_mod(base: i64, exp: i64, modulus: i64) -> i64 {
    let (mut result, mut b, mut e) = (1 % modulus, base % modulus, exp);
    while e > 0 {
        if e % 2 == 1 {
            result = result * b % modulus;
        }
        b = b * b % modulus;
        e /= 2;
    }
    result
}

fn get_good_indices(variables: &[[i64; 4]], target: i64) -> Vec<i64> {
    let mut good = Vec::new();
    for (i, v) in variables.iter().enumerate() {
        if power_mod(power_mod(v[0], v[1], 10), v[2], v[3]) == target {
            good.push(i as i64);
        }
    }
    good
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn main() {
    let (count, rounds) = (10000, 3i64);
    let mut seed = 2961i64;
    let mut cases: Vec<(Vec<[i64; 4]>, i64)> = Vec::new();
    for _ in 0..count {
        let variables: Vec<[i64; 4]> = (0..100)
            .map(|_| {
                let mut v = [0i64; 4];
                for p in v.iter_mut() {
                    *p = 1 + next_random(&mut seed) % 1000;
                }
                v
            })
            .collect();
        let target = next_random(&mut seed) % 10;
        cases.push((variables, target));
    }
    let mut check = 0i64;
    for round in 0..rounds {
        for (variables, target) in &cases {
            for i in get_good_indices(variables, *target) {
                check = (check * 31 + i + round) % 1000000007;
            }
        }
    }
    println!("{count} lists of 100 variables, {rounds} rounds: checksum {check}");
}
