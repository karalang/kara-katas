// LeetCode #2640: Find the Score of All Prefixes of an Array -- the ★ arm
// in Rust, benched: one walk keeping the largest number so far and the
// score so far, and the same workload as score.kara.

fn find_prefix_score(nums: &[i64]) -> Vec<i64> {
    let mut answer = Vec::new();
    let mut largest = 0;
    let mut score = 0;
    for &x in nums {
        largest = largest.max(x);
        score += x + largest;
        answer.push(score);
    }
    answer
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn wide(seed: &mut i64) -> i64 {
    let hi = next_random(seed);
    hi * 32768 + next_random(seed)
}

fn main() {
    let n = 100000i64;
    let mut seed = 2640i64;
    let mut nums: Vec<i64> = (0..n).map(|_| wide(&mut seed) % 1000000 + 1).collect();
    let mut check = 0i64;
    for pass in 0..3000i64 {
        for _ in 0..100 {
            let at = wide(&mut seed) % n;
            nums[at as usize] = wide(&mut seed) % 1000000 + 1;
        }
        let total: i64 = find_prefix_score(&nums).iter().sum();
        check = (check * 31 + total % 1000000007 + pass) % 1000000007;
    }
    println!("3000 passes over 100000 numbers: checksum {}", check);
}
