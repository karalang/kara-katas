// LeetCode #2652: Sum Multiples -- the ★ arm in Rust, benched: every
// number from 1 to n, added when 3, 5 or 7 divides it, and the same
// workload as multiples.kara.

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn sum_of_multiples(n: i64) -> i64 {
    let mut total = 0;
    for k in 1..n + 1 {
        if k % 3 == 0 || k % 5 == 0 || k % 7 == 0 {
            total += k;
        }
    }
    total
}

fn main() {
    let mut seed = 2652i64;
    let mut check: i64 = 0;
    for q in 0..600i64 {
        let hi = next_random(&mut seed);
        let n = (hi * 32768 + next_random(&mut seed)) % 1000000 + 1;
        check = (check * 1009 + sum_of_multiples(n) + q) % 1000000007;
    }
    println!("600 questions of n up to 1000000: checksum {}", check);
}
