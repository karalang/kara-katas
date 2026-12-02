// LeetCode #2549 bench, Rust: the ★ arm (n - 1 numbers on the board,
// except a lone 1) over 1000000 values of n, 10 passes.

fn distinct_integers(n: i64) -> i64 {
    if n == 1 { 1 } else { n - 1 }
}

fn main() {
    let mut seed: i64 = 2549;
    let mut next_random = || {
        seed = (seed * 1103515245 + 12345) % 2147483648;
        seed / 65536
    };
    let mut numbers: Vec<i64> = Vec::new();
    for _ in 0..1000000 {
        numbers.push(next_random() % 100 + 1);
    }
    let n = numbers.len() as i64;
    let mut check: i64 = 0;
    for pass in 0..10 {
        let start = check % n;
        for i in 0..n {
            let a = distinct_integers(numbers[((start + i) % n) as usize]);
            check = (check * 31 + a + 100 + pass) % 1000000007;
        }
    }
    println!("10 passes over 1000000 values of n: checksum {}", check);
}
