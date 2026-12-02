// LeetCode #2578: Split With Minimum Sum -- the ★ arm's sorted digits
// dealt out in turn, benched; mirrors split.kara.

fn split_num(num: i64) -> i64 {
    let mut digits = Vec::new();
    let mut rest = num;
    while rest > 0 {
        digits.push(rest % 10);
        rest /= 10;
    }
    digits.sort();
    let mut first = 0;
    let mut second = 0;
    for (i, &d) in digits.iter().enumerate() {
        if i % 2 == 0 {
            first = first * 10 + d;
        } else {
            second = second * 10 + d;
        }
    }
    first + second
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn main() {
    let mut seed = 2578;
    let mut check: i64 = 0;
    for _ in 0..2000000 {
        let hi = next_random(&mut seed);
        let num = (hi * 32768 + next_random(&mut seed)) % 999999991 + 10;
        check = (check * 31 + split_num(num)) % 1000000007;
    }
    println!("2000000 numbers to 10^9: checksum {}", check);
}
