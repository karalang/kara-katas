// LeetCode #3082 bench -- the ★ arm: each value out of both, in the
// outer subsequence only, or in both; ways[s] over the inner sums
// doubles and takes in the ways that reach s with the value.

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn sum_of_power(nums: &[i64], k: i64) -> i64 {
    let modulus = 1000000007;
    let mut ways = vec![0i64; (k + 1) as usize];
    ways[0] = 1;
    for x in nums.iter() {
        for s in (0..=k).rev() {
            let with = if s >= *x { ways[(s - *x) as usize] } else { 0 };
            ways[s as usize] = (2 * ways[s as usize] + with) % modulus;
        }
    }
    ways[k as usize]
}

fn main() {
    let (count, size, k, rounds) = (500, 100, 100, 10);
    let mut seed = 3082;
    let mut cases: Vec<Vec<i64>> = Vec::new();
    for _ in 0..count {
        cases.push((0..size).map(|_| 1 + next_random(&mut seed) % 60).collect());
    }
    let mut check: i64 = 0;
    for round in 0..rounds {
        for nums in cases.iter() {
            check = (check * 31 + sum_of_power(nums, k) + round) % 1000000007;
        }
    }
    println!("{} arrays of {} values up to 60 with k = {}, {} rounds: checksum {}", count, size, k, rounds, check);
}
