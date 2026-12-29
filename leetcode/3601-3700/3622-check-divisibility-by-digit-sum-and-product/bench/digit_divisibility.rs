// LeetCode #3622 bench -- Rust: the star
// arm (one pass over the digits,
// accumulating digit sum and product
// side by side, then n % (sum + product)
// == 0) on 5000000 random n in
// 1..=1000000 from the LCG (seed 3622,
// two draws per case combined as
// (hi * 32768 + lo) % 1000000 + 1, since
// one draw is below 32768). Each case
// draws n, checks it, and folds the
// answer (1 for true, 0 for false) into
// the checksum. Generation is inside the
// timed region.

fn check_divisibility(n: i64) -> bool {
    if n <= 0 {
        return false;
    }
    let mut sum: i64 = 0;
    let mut product: i64 = 1;
    let mut x = n;
    while x > 0 {
        let d = x % 10;
        sum += d;
        product *= d;
        x /= 10;
    }
    n % (sum + product) == 0
}

fn fold_check(check: i64, got: bool) -> i64 {
    let v = if got { 1 } else { 0 };
    (check * 131 + v) % 1000000007
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn random_n(seed: &mut i64) -> i64 {
    let hi = next_random(seed);
    let lo = next_random(seed);
    (hi * 32768 + lo) % 1000000 + 1
}

fn main() {
    let mut seed: i64 = 3622;
    let mut check: i64 = 0;
    for _ in 0..5000000 {
        let n = random_n(&mut seed);
        check = fold_check(check, check_divisibility(n));
    }
    println!("5000000 random cases: checksum {}", check);
}
