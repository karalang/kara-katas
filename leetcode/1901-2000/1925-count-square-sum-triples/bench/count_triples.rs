// LeetCode #1925: Count Square Sum Triples -- bench: the ★ arm, 3000 calls,
// each `n` from 200 to 250 drawn from the checksum so far

fn count_triples(n: i64) -> i64 {
    let mut count = 0;
    for a in 1..n + 1 {
        for b in 1..n + 1 {
            let sum = a * a + b * b;
            let c = sum.isqrt();
            if c <= n && c * c == sum {
                count += 1;
            }
        }
    }
    count
}

fn main() {
    let mut check: i64 = 0;
    for i in 0..3000i64 {
        let n = 200 + (check + i) % 51;
        check = (check * 31 + count_triples(n)) % 1000000007;
    }
    println!("3000 calls: checksum {}", check);
}
