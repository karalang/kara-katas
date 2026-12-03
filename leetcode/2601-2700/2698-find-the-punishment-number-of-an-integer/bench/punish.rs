// LeetCode #2698: Find the Punishment Number of an Integer -- benchmark.
// The ★ arm's split of the square by powers of ten. The same workload as
// punish.kara, punish.c, go-seq/main.go and punish.py.

fn splits(x: i64, target: i64) -> bool {
    if target < 0 {
        return false;
    }
    if x == target {
        return true;
    }
    let mut p = 10;
    while p <= x {
        if splits(x / p, target - x % p) {
            return true;
        }
        p *= 10;
    }
    false
}

fn punishment_number(n: i64) -> i64 {
    let mut total = 0;
    for i in 1..=n {
        if splits(i * i, i) {
            total += i * i;
        }
    }
    total
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn main() {
    let mut seed = 2698i64;
    let mut check = 0i64;
    for pass in 0..500 {
        let n = next_random(&mut seed) % 10000 + 1;
        check = (check * 1009 + punishment_number(n) + pass) % 1000000007;
    }
    println!("500 passes of n up to 10000: checksum {}", check);
}
