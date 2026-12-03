// LeetCode #3258 -- a sliding window: a substring that satisfies the
// k-constraint still does with a digit dropped from its left, so for
// each right end the valid left ends form a run up to it. The window
// keeps a count of each digit and drops digits from its left while both
// counts are over k; every left end inside it counts. O(n)

fn count_k_constraint_substrings(s: &str, k: i64) -> i64 {
    let digits: Vec<char> = s.chars().collect();
    let mut count = [0i64, 0];
    let mut left = 0;
    let mut total = 0i64;
    for (right, &c) in digits.iter().enumerate() {
        count[if c == '1' { 1 } else { 0 }] += 1;
        while count[0] > k && count[1] > k {
            count[if digits[left] == '1' { 1 } else { 0 }] -= 1;
            left += 1;
        }
        total += (right - left + 1) as i64;
    }
    total
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn digits(count: usize, one_in: i64, seed: &mut i64) -> String {
    // each digit a 1 one time in one_in, else a 0
    let mut s = String::new();
    for _ in 0..count {
        s.push(if next_random(seed) % one_in == 0 { '1' } else { '0' });
    }
    s
}

fn main() {
    // 200000 strings of 50 digits, the constraints' most, a 1 one time in
    // 1 to 4, each with k from 1 to 10, all drawn before any is answered
    let mut seed = 3258;
    let mut cases: Vec<(String, i64)> = Vec::new();
    for _ in 0..200000 {
        let one_in = 1 + next_random(&mut seed) % 4;
        let s = digits(50, one_in, &mut seed);
        cases.push((s, 1 + next_random(&mut seed) % 10));
    }
    let mut total = 0i64;
    let mut check = 0i64;
    for (s, k) in &cases {
        let substrings = count_k_constraint_substrings(s, *k);
        total += substrings;
        check = (check * 31 + substrings + k) % 1000000007;
    }
    println!("200000 strings of 50 digits: substring sum {}, checksum {}", total, check);
}
