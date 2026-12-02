// LeetCode #2917: Find the K-or of an Array -- the bench's Rust mirror
// (see k_or.kara).

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn find_k_or(nums: &[i64], k: i64) -> i64 {
    let mut answer = 0;
    for bit in 0..31 {
        if nums.iter().filter(|&&x| (x >> bit) & 1 == 1).count() as i64 >= k {
            answer |= 1 << bit;
        }
    }
    answer
}

fn main() {
    let (count, rounds, n) = (4000usize, 30usize, 50usize);
    let mut seed = 2917i64;
    let mut cases: Vec<Vec<i64>> = Vec::new();
    for _ in 0..count {
        let odds = 2 + next_random(&mut seed) % 7;
        let mut nums = Vec::new();
        for _ in 0..n {
            let mut x = 0i64;
            for bit in 0..31 {
                if next_random(&mut seed) % odds == 0 {
                    x |= 1 << bit;
                }
            }
            nums.push(x);
        }
        cases.push(nums);
    }
    let mut check = 0i64;
    for round in 0..rounds {
        for (c, nums) in cases.iter().enumerate() {
            let k = (1 + (c + round * 7) % n) as i64;
            check = (check * 31 + find_k_or(nums, k)) % 1000000007;
        }
    }
    println!("{count} arrays of {n}, {rounds} rounds: checksum {check}");
}
