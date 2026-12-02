// LeetCode #2609: Find the Longest Balanced Substring of a Binary String
// -- the ★ arm in Rust, benched: the same one pass over the runs, and the
// same workload as balanced.kara.

fn find_the_longest_balanced_substring(s: &str) -> i64 {
    let (mut zeros, mut ones, mut best) = (0i64, 0i64, 0i64);
    let mut previous = ' ';
    for c in s.chars() {
        if c == '0' {
            if previous == '1' {
                zeros = 0;
                ones = 0;
            }
            zeros += 1;
        } else {
            ones += 1;
            best = best.max(2 * zeros.min(ones));
        }
        previous = c;
    }
    best
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn main() {
    let n: i64 = 200000;
    let mut seed: i64 = 2609;
    let mut digits: Vec<char> = Vec::new();
    let mut digit = '0';
    while (digits.len() as i64) < n {
        let run = next_random(&mut seed) % 20 + 1;
        for _ in 0..run.min(n - digits.len() as i64) {
            digits.push(digit);
        }
        digit = if digit == '0' { '1' } else { '0' };
    }
    let mut check: i64 = 0;
    for pass in 0..100 {
        for _ in 0..10 {
            let hi = next_random(&mut seed);
            let i = ((hi * 32768 + next_random(&mut seed)) % n) as usize;
            digits[i] = if digits[i] == '0' { '1' } else { '0' };
        }
        let s: String = digits.iter().collect();
        check = (check * 31 + find_the_longest_balanced_substring(&s) + pass) % 1000000007;
    }
    println!("100 passes over 200000 digits: checksum {}", check);
}
