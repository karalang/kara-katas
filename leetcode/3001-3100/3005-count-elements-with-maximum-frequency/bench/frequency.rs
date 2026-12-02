// LeetCode #3005: Count Elements With Maximum Frequency -- the bench twin
// of frequency.kara: each value's count in a table of 101, then the
// highest count, and every count that reaches it added up.

fn max_frequency_elements(nums: &[i64]) -> i64 {
    let mut count = vec![0i64; 101];
    for &x in nums {
        count[x as usize] += 1;
    }
    let top = *count.iter().max().unwrap();
    count.iter().filter(|&&c| c == top).sum()
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn main() {
    let (count, rounds) = (100000i64, 5i64);
    let mut seed = 3005;
    let mut cases: Vec<Vec<i64>> = Vec::new();
    for _ in 0..count {
        let top = [3, 10, 100][(next_random(&mut seed) % 3) as usize];
        cases.push((0..100).map(|_| 1 + next_random(&mut seed) % top).collect());
    }
    let mut check = 0;
    for round in 0..rounds {
        for nums in &cases {
            check = (check * 31 + max_frequency_elements(nums) + round) % 1000000007;
        }
    }
    println!("{} arrays of 100 values, {} rounds: checksum {}", count, rounds, check);
}
