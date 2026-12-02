// LeetCode #2996: Smallest Missing Integer Greater Than Sequential Prefix
// Sum -- the bench twin of missing.kara: the run summed, the numbers
// marked in a table of 51, and the first unmarked one from the sum up.

fn missing_integer(nums: &[i64]) -> i64 {
    let mut sum = nums[0];
    let mut i = 1;
    while i < nums.len() && nums[i] == nums[i - 1] + 1 {
        sum += nums[i];
        i += 1;
    }
    let mut seen = [false; 51];
    for &x in nums {
        seen[x as usize] = true;
    }
    let mut x = sum;
    while x <= 50 && seen[x as usize] {
        x += 1;
    }
    x
}

static mut SEED: i64 = 2996;

fn next_random() -> i64 {
    unsafe {
        SEED = (SEED * 1103515245 + 12345) % 2147483648;
        SEED / 65536
    }
}

fn main() {
    let (count, rounds) = (100000, 100i64);
    let mut cases: Vec<Vec<i64>> = Vec::new();
    for _ in 0..count {
        let start = 1 + next_random() % 50;
        let len = 1 + next_random() % (51 - start);
        let mut nums: Vec<i64> = (start..start + len).collect();
        while nums.len() < 50 {
            nums.push(1 + next_random() % 50);
        }
        cases.push(nums);
    }
    let mut check = 0i64;
    for round in 0..rounds {
        for nums in &cases {
            check = (check * 31 + missing_integer(nums) + round) % 1000000007;
        }
    }
    println!("{} lists of 50 numbers, {} rounds: checksum {}", count, rounds, check);
}
