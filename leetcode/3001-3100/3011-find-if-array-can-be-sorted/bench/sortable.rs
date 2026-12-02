// LeetCode #3011: Find if Array Can Be Sorted -- the bench twin of
// sortable.kara: one pass over the runs of neighbours sharing a set-bit
// count, each run's smallest checked against the previous run's largest.

fn can_sort_array(nums: &[i64]) -> bool {
    let mut before = 0;
    let mut low = nums[0];
    let mut high = nums[0];
    for i in 1..nums.len() {
        if nums[i].count_ones() == nums[i - 1].count_ones() {
            low = low.min(nums[i]);
            high = high.max(nums[i]);
        } else {
            if low < before {
                return false;
            }
            before = high;
            low = nums[i];
            high = nums[i];
        }
    }
    low >= before
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn main() {
    let (count, rounds) = (100000i64, 2i64);
    let mut seed = 3011;
    let mut cases: Vec<Vec<i64>> = Vec::new();
    for c in 0..count {
        let kind = c % 4;
        let mut nums: Vec<i64> = (0..100)
            .map(|_| match kind {
                0 => 1 << (next_random(&mut seed) % 8),
                1 => 1 + next_random(&mut seed) % 3,
                2 => 1 + next_random(&mut seed) % 8,
                _ => 1 + next_random(&mut seed) % 255,
            })
            .collect();
        if kind == 3 {
            nums.sort();
            let i = (next_random(&mut seed) % 100) as usize;
            let j = (next_random(&mut seed) % 100) as usize;
            nums.swap(i, j);
        }
        cases.push(nums);
    }
    let mut check = 0;
    for round in 0..rounds {
        for nums in &cases {
            check = (check * 31 + if can_sort_array(nums) { 2 } else { 1 } + round) % 1000000007;
        }
    }
    println!("{} arrays of 100 values, {} rounds: checksum {}", count, rounds, check);
}
