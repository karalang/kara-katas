// LeetCode #1891 bench -- Rust: the star arm (binary search the
// piece length, counting with an early stop at k) on 50 rounds of
// 20000 ribbons of length 1 to 100000 from the LCG, k = 30000.
fn pieces(ribbons: &[i64], len: i64, cap: i64) -> i64 {
    let mut count: i64 = 0;
    for r in ribbons {
        count += r / len;
        if count >= cap {
            return count;
        }
    }
    count
}

fn max_length(ribbons: &[i64], k: i64) -> i64 {
    let mut hi = *ribbons.iter().max().unwrap();
    let mut lo: i64 = 0;
    while lo < hi {
        let mid = (lo + hi + 1) / 2;
        if pieces(ribbons, mid, k) >= k {
            lo = mid;
        } else {
            hi = mid - 1;
        }
    }
    lo
}

fn main() {
    let mut seed: i64 = 1891;
    let mut check: i64 = 0;
    for _ in 0..50 {
        let ribbons: Vec<i64> = (0..20000)
            .map(|_| {
                seed = (seed * 1103515245 + 12345) % 2147483648;
                1 + (seed / 65536) % 100000
            })
            .collect();
        let got = max_length(&ribbons, 30000);
        check = (check * 131 + got + 1) % 1000000007;
    }
    println!("50 rounds of 20000 ribbons: checksum {}", check);
}
