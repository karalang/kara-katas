// LeetCode #3336 -- the bench in Rust, the ★ arm: a table by the gcd of
// the first subsequence and the gcd of the second, 0 standing for one
// still empty: each number is left out, or joins the first, or joins the
// second, moving its count to the new pair of gcds. The answer is the
// pairs whose two gcds are the same and not 0.

const MOD: i64 = 1000000007;

fn gcd(a: i64, b: i64) -> i64 {
    if b == 0 { a } else { gcd(b, a % b) }
}

fn subsequence_pair_count(nums: &Vec<i64>) -> i64 {
    let m = *nums.iter().max().unwrap() as usize;
    let mut ways: Vec<Vec<i64>> = vec![vec![0; m + 1]; m + 1];
    ways[0][0] = 1;
    for &x in nums {
        let mut next = ways.clone();
        for g1 in 0..m + 1 {
            for g2 in 0..m + 1 {
                let w = ways[g1][g2];
                if w != 0 {
                    let first = gcd(g1 as i64, x) as usize;
                    next[first][g2] = (next[first][g2] + w) % MOD;
                    let second = gcd(g2 as i64, x) as usize;
                    next[g1][second] = (next[g1][second] + w) % MOD;
                }
            }
        }
        ways = next;
    }
    let mut count = 0;
    for g in 1..m + 1 {
        count = (count + ways[g][g]) % MOD;
    }
    count
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn main() {
    // 4 arrays of 200 numbers, the constraints' most, from 1 to 200, the
    // largest, all drawn before any is answered
    let mut seed: i64 = 3336;
    let arrays: Vec<Vec<i64>> = (0..4).map(|_| (0..200).map(|_| 1 + next_random(&mut seed) % 200).collect()).collect();
    let mut total: i64 = 0;
    let mut check: i64 = 0;
    for nums in &arrays {
        let count = subsequence_pair_count(nums);
        total += count;
        check = (check * 31 + count) % 1000000007;
    }
    println!("{} arrays of 200 numbers: sum {}, checksum {}", arrays.len(), total, check);
}
