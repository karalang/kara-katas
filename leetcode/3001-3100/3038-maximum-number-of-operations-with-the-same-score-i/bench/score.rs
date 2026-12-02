// LeetCode #3038: Maximum Number of Operations With the Same Score I --
// the bench twin of score.kara: the first two elements fix the score,
// and pairs are taken from the front two at a time while each sums to
// it.
fn max_operations(nums: &Vec<i64>) -> i64 {
    let score = nums[0] + nums[1];
    let mut count = 0;
    let mut i = 0;
    while i + 1 < nums.len() && nums[i] + nums[i + 1] == score {
        count += 1;
        i += 2;
    }
    count
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn main() {
    let (count, size, rounds) = (50000, 100, 50i64);
    let mut seed = 3038;
    let mut cases: Vec<Vec<i64>> = Vec::new();
    for _ in 0..count {
        let mut nums: Vec<i64> = Vec::new();
        while nums.len() < size {
            if nums.len() >= 2 && next_random(&mut seed) % 64 != 0 {
                let score = nums[0] + nums[1];
                let a = 1 + next_random(&mut seed) % (score - 1);
                nums.push(a);
                nums.push(score - a);
            } else {
                nums.push(1 + next_random(&mut seed) % 1000);
            }
        }
        cases.push(nums);
    }
    let mut check: i64 = 0;
    for round in 0..rounds {
        for nums in cases.iter() {
            check = (check * 31 + max_operations(nums) + round) % 1000000007;
        }
    }
    println!("{} arrays of {} values, {} rounds: checksum {}", count, size, rounds, check);
}
