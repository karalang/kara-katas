// LeetCode #2544 bench, Rust: the ★ arm (the digits from the right with
// alternating signs, negated when the count is even) over 1000000
// numbers, 10 passes.

fn alternate_digit_sum(mut n: i64) -> i64 {
    let (mut total, mut sign, mut count) = (0, 1, 0);
    while n > 0 {
        total += sign * (n % 10);
        sign = -sign;
        count += 1;
        n /= 10;
    }
    if count % 2 == 1 { total } else { -total }
}

fn main() {
    let mut seed: i64 = 2544;
    let mut next_random = || {
        seed = (seed * 1103515245 + 12345) % 2147483648;
        seed / 65536
    };
    let mut numbers: Vec<i64> = Vec::new();
    for _ in 0..1000000 {
        let a = next_random();
        numbers.push((a * 32768 + next_random()) % 1000000000 + 1);
    }
    let n = numbers.len() as i64;
    let mut check: i64 = 0;
    for pass in 0..10 {
        let start = check % n;
        for i in 0..n {
            let a = alternate_digit_sum(numbers[((start + i) % n) as usize]);
            check = (check * 31 + a + 100 + pass) % 1000000007;
        }
    }
    println!("10 passes over 1000000 numbers: checksum {}", check);
}
