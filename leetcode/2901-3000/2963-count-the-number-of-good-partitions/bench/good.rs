// LeetCode #2963: Count the Number of Good Partitions -- Rust mirror of
// good.kara (★): each number's last place in a `HashMap`, then one scan
// that closes a block where it reaches the furthest last place.
use std::collections::HashMap;

const P: i64 = 1000000007;

fn number_of_good_partitions(nums: &[i64]) -> i64 {
    let mut last: HashMap<i64, usize> = HashMap::new();
    for (i, &x) in nums.iter().enumerate() {
        last.insert(x, i);
    }
    let (mut reach, mut ways) = (0usize, 1i64);
    for (i, x) in nums.iter().enumerate() {
        reach = reach.max(last[x]);
        if i == reach && i + 1 < nums.len() {
            ways = ways * 2 % P;
        }
    }
    ways
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn main() {
    let (count, rounds) = (2000i64, 5i64);
    let mut seed = 2963i64;
    let cases: Vec<Vec<i64>> = (0..count)
        .map(|_| (0..1000i64).map(|i| 1 + i / 10 * 10 + next_random(&mut seed) % 12).collect())
        .collect();
    let mut check = 0i64;
    for round in 0..rounds {
        for nums in cases.iter() {
            check = (check * 31 + number_of_good_partitions(nums) + round) % 1000000007;
        }
    }
    println!("{count} arrays of 1000 numbers, {rounds} rounds: checksum {check}");
}
