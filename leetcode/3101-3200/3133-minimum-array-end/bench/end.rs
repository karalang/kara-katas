// LeetCode #3133 -- the ★ arm in Rust: x with n - 1 written into its zero
// bits, lowest first.

fn min_end(n: i64, x: i64) -> i64 {
    let mut result = x;
    let mut rest = n - 1;
    let mut bit = 0;
    while rest > 0 {
        if (x >> bit) & 1 == 0 {
            result |= (rest & 1) << bit;
            rest >>= 1;
        }
        bit += 1;
    }
    result
}

fn main() {
    let count: i64 = 1200000;
    let mut check: i64 = 0;
    for i in 0..count {
        let n = 1 + i * 2654435761 % 100000000;
        let x = 1 + (i * 40503 + 12345) % 100000000;
        check = (check * 31 + min_end(n, x) % 1000000007) % 1000000007;
    }
    println!("{count} pairs up to 10^8: checksum {check}");
}
