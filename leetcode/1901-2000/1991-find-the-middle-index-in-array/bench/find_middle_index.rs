// LeetCode #1991 bench: ten arrays of 100 values from -1000 to 1000
// drawn once, each with a middle made at a random place; then 1000000 calls
// of the ★ arm, each on an array the checksum so far picks with one value
// punched to one the checksum picks.

fn find_middle_index(nums: &[i64]) -> i64 {
    // the sum to the left of each place kept as the walk goes, and the sum
    // to its right the total less that and the place's own value; the
    // first place where the two agree
    let total: i64 = nums.iter().sum();
    let mut left = 0;
    for i in 0..nums.len() {
        if left == total - left - nums[i] {
            return i as i64;
        }
        left += nums[i];
    }
    -1
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn main() {
    let mut seed = 1991;
    let mut sets: Vec<Vec<i64>> = Vec::new();
    for _ in 0..10 {
        let mut nums: Vec<i64> = (0..100).map(|_| next_random(&mut seed) % 2001 - 1000).collect();
        // a middle at place m: the last value set so that the right side's
        // sum matches the left's, when that stays within 1000
        let m = (next_random(&mut seed) % 99) as usize;
        let left: i64 = nums[0..m].iter().sum();
        let right: i64 = nums[m + 1..99].iter().sum();
        let last = left - right;
        if (-1000..=1000).contains(&last) {
            nums[99] = last;
        }
        sets.push(nums);
    }
    let mut check: i64 = 0;
    for _ in 0..1000000 {
        let k = (check % 10) as usize;
        let place = (check % 100) as usize;
        let old = sets[k][place];
        sets[k][place] = check % 2001 - 1000;
        check = (check * 31 + find_middle_index(&sets[k]) + 2) % 1000000007;
        sets[k][place] = old;
    }
    println!("1000000 calls: checksum {}", check);
}
