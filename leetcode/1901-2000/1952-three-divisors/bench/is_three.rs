// LeetCode #1952 bench: 3000000 calls of the ★ arm, each on the `n` from 1
// to 10^4 the checksum so far picks, half of them squares.

fn is_three(n: i64) -> bool {
    // exactly three divisors, 1, p and p^2, is the square of a prime
    let mut r = 1;
    while (r + 1) * (r + 1) <= n {
        r += 1;
    }
    if r * r != n || r < 2 {
        return false;
    }
    let mut d = 2;
    while d * d <= r {
        if r % d == 0 {
            return false;
        }
        d += 1;
    }
    true
}

fn main() {
    let mut check: i64 = 0;
    for _ in 0..3000000 {
        let r = 1 + check % 100;
        let n = if check % 2 == 0 { r * r } else { 1 + check % 10000 };
        check = (check * 31 + if is_three(n) { 7 } else { 3 }) % 1000000007;
    }
    println!("3000000 calls: checksum {}", check);
}
