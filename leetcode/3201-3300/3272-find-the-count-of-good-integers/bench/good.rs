// LeetCode #3272 -- the bench, in Rust, the same as good.kara: every
// palindrome of n digits from its first half as text, those k divides
// gathered by their sorted digits in a HashSet, each multiset counting
// its arrangements with no leading zero.
use std::collections::HashSet;

fn factorial(n: i64) -> i64 {
    (1..n + 1).product()
}

fn count_good_integers(n: i64, k: i64) -> i64 {
    let half = (n + 1) / 2;
    let mut low = 1i64;
    for _ in 1..half {
        low *= 10;
    }
    let mut seen: HashSet<String> = HashSet::new();
    for first in low..low * 10 {
        let text = first.to_string();
        let tail: String = text.chars().rev().skip((n % 2) as usize).collect();
        let palindrome = text + &tail;
        if palindrome.parse::<i64>().unwrap() % k == 0 {
            let mut digits: Vec<char> = palindrome.chars().collect();
            digits.sort();
            seen.insert(digits.iter().collect());
        }
    }
    let mut total = 0;
    for key in seen.iter() {
        let mut counts = [0i64; 10];
        for c in key.chars() {
            counts[(c as i64 - '0' as i64) as usize] += 1;
        }
        let mut arrangements = factorial(n);
        for &c in counts.iter() {
            arrangements /= factorial(c);
        }
        if counts[0] > 0 {
            let mut leading = factorial(n - 1) / factorial(counts[0] - 1);
            for d in 1..10 {
                leading /= factorial(counts[d]);
            }
            arrangements -= leading;
        }
        total += arrangements;
    }
    total
}

fn main() {
    // every n from 1 to 10 and k from 1 to 9, the constraints' whole
    // range, 3 rounds
    let mut total = 0i64;
    let mut check = 0i64;
    for _ in 0..3 {
        for n in 1..11 {
            for k in 1..10 {
                let count = count_good_integers(n, k);
                total += count;
                check = (check * 31 + count) % 1000000007;
            }
        }
    }
    println!("90 cases, 3 rounds: count sum {}, checksum {}", total, check);
}
