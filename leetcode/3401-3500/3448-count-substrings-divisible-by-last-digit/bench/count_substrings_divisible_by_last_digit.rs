// LeetCode #3448 bench -- Rust: the star arm
// (divisibility-rule casework on the last digit,
// prefix digit-sum frequencies for 3/6/9, suffix
// rules for 4/8, a 7-state residue DP for 7) on 40
// random cases from the LCG: digit strings of
// 40000..60000 digits, each digit 0..9. The
// checksum folds in each case's answer. Generation
// is inside the timed region.

fn count_substrings(digits: &[i64]) -> i64 {
    let mut ans: i64 = 0;
    let mut freq3 = [0i64; 3];
    freq3[0] = 1;
    let mut freq9 = [0i64; 9];
    freq9[0] = 1;
    let mut digit_sum: i64 = 0;
    let mut dp7 = [0i64; 7];
    let mut prev: i64 = 0;
    let mut prev2: i64 = 0;
    for (i, &d) in digits.iter().enumerate() {
        let i = i as i64;
        digit_sum += d;
        let mut next7 = [0i64; 7];
        for r in 0..7i64 {
            next7[((r * 10 + d) % 7) as usize] += dp7[r as usize];
        }
        next7[(d % 7) as usize] += 1;
        dp7 = next7;
        if d == 1 || d == 2 || d == 5 {
            ans += i + 1;
        } else if d == 3 || d == 6 {
            ans += freq3[(digit_sum % 3) as usize];
        } else if d == 9 {
            ans += freq9[(digit_sum % 9) as usize];
        } else if d == 4 {
            ans += 1;
            if i >= 1 && (prev * 10 + d) % 4 == 0 {
                ans += i;
            }
        } else if d == 8 {
            ans += 1;
            if i >= 1 && (prev * 10 + d) % 8 == 0 {
                ans += 1;
            }
            if i >= 2 && (prev2 * 100 + prev * 10 + d) % 8 == 0 {
                ans += i - 1;
            }
        } else if d == 7 {
            ans += dp7[0];
        }
        freq3[(digit_sum % 3) as usize] += 1;
        freq9[(digit_sum % 9) as usize] += 1;
        prev2 = prev;
        prev = d;
    }
    ans
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn main() {
    let mut seed: i64 = 3448;
    let mut check: i64 = 0;
    for _case in 0..40 {
        let n = 40000 + next_random(&mut seed) % 20001;
        let mut digits: Vec<i64> = Vec::new();
        for _i in 0..n {
            digits.push(next_random(&mut seed) % 10);
        }
        check = (check * 131 + count_substrings(&digits)) % 1000000007;
    }
    println!("40 queries: checksum {}", check);
}
