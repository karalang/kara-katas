// LeetCode #3345 -- the bench in Rust, the ★ arm: counting up from `n`,
// each number's digits peeled off with `% 10` and `/ 10` and multiplied,
// and the first whose product `t` divides is the answer.

fn digit_product(x: i64) -> i64 {
    let mut product = 1;
    let mut rest = x;
    while rest > 0 {
        product *= rest % 10;
        rest /= 10;
    }
    product
}

fn smallest_number(n: i64, t: i64) -> i64 {
    let mut x = n;
    while digit_product(x) % t != 0 {
        x += 1;
    }
    x
}

fn main() {
    // every n from 1 to 1000000 with every t from 1 to 10
    let mut total: i64 = 0;
    let mut check: i64 = 0;
    for n in 1..1000001i64 {
        for t in 1..11i64 {
            let x = smallest_number(n, t);
            total += x;
            check = (check * 31 + x) % 1000000007;
        }
    }
    println!("every n to 1000000, every t to 10: sum {}, checksum {}", total, check);
}
