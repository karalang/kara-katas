// LeetCode #3536 bench -- Rust: the star arm
// (one pass keeping the two largest digits)
// on 8000000 values generated in the loop
// from the LCG (seed 3536): each step
// advances seed = (seed * 1103515245 +
// 12345) % 2147483648 and takes n = 10 +
// seed % 999999991, covering the full
// constraint range 10..=10^9. Generation is
// inside the timed region. The checksum
// folds in every answer as check = (check *
// 131 + got) % 1000000007.

fn max_product(n: i64) -> i64 {
    let mut x = n;
    let mut top: i64 = 0;
    let mut second: i64 = 0;
    while x > 0 {
        let d = x % 10;
        if d > top {
            second = top;
            top = d;
        } else if d > second {
            second = d;
        }
        x /= 10;
    }
    top * second
}

fn main() {
    let mut seed: i64 = 3536;
    let mut check: i64 = 0;
    for _ in 0..8000000 {
        seed = (seed * 1103515245 + 12345) % 2147483648;
        let n = 10 + seed % 999999991;
        check = (check * 131 + max_product(n)) % 1000000007;
    }
    println!("8000000 values: checksum {}", check);
}
