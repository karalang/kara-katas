// LeetCode #3370 -- the bench in Rust, the ★ arm: the numbers whose binary
// is all 1s, each twice the last and one more, walked up to the first no
// less than n.

fn smallest_number(n: i64) -> i64 {
    let mut x = 1;
    while x < n {
        x = 2 * x + 1;
    }
    x
}

// ---- the bench ---------------------------------------------------------

fn main() {
    // 9 * 10^6 values of n from 1 to 1000, the constraints' range, the
    // i-th 1 + (7919 i + the running sum % 10) % 1000, so no answer can
    // be worked out ahead of the one before
    let mut total: i64 = 0;
    let mut check: i64 = 0;
    for i in 0..9000000i64 {
        let got = smallest_number(1 + (7919 * i + total % 10) % 1000);
        total += got;
        check = (check * 31 + got) % 1000000007;
    }
    println!("9000000 n: sum {}, checksum {}", total, check);
}
