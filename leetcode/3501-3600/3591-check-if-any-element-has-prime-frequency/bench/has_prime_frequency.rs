// Bench for LeetCode #3591: the star arm on
// 30000 cases of n = 100 (the constraint
// ceiling), generated in the loop. In case c
// the base value at index i is
// ((i % 25) * 37 + c * 17) % 101: each
// residue i % 25 occurs exactly four times
// and r -> (37r + 17c) % 101 is injective
// for r in 0..24, so the base case has 25
// values with frequency 4 each -- composite,
// so the answer is false and the scan of the
// frequency table runs to the end. In every
// third case (c % 3 == 0) the first two
// slots are stolen to the value 100, leaving
// their base values with frequency 3 (prime)
// and giving 100 two extra occurrences, so
// exactly those cases answer true. Scaling
// is by many in-constraint cases, since one
// case is capped at n = 100. Generation is
// inside the timed region for every
// implementation. The sink folds every
// answer as check = (check * 131 + bit) %
// 1000000007, bit 1 for true and 0 for
// false, and prints "30000 cases: checksum
// N".

fn has_prime_frequency(nums: &[i64]) -> bool {
    let n = nums.len() as i64;
    let mut is_prime = vec![true; (n + 1) as usize];
    is_prime[0] = false;
    if n >= 1 {
        is_prime[1] = false;
    }
    let mut p: i64 = 2;
    while p * p <= n {
        if is_prime[p as usize] {
            let mut m = p * p;
            while m <= n {
                is_prime[m as usize] = false;
                m += p;
            }
        }
        p += 1;
    }
    let mut counts = vec![0i64; 101];
    for x in nums {
        counts[*x as usize] += 1;
    }
    for c in counts.iter() {
        if *c >= 2 && is_prime[*c as usize] {
            return true;
        }
    }
    false
}

fn main() {
    let mut check: i64 = 0;
    for c in 0..30000i64 {
        let mut nums: Vec<i64> = Vec::new();
        for i in 0..100i64 {
            if c % 3 == 0 && i < 2 {
                nums.push(100);
            } else {
                nums.push(((i % 25) * 37
                    + c * 17) % 101);
            }
        }
        let bit = if has_prime_frequency(&nums) {
            1
        } else {
            0
        };
        check = (check * 131 + bit)
            % 1000000007;
    }
    println!("30000 cases: checksum {}", check);
}
