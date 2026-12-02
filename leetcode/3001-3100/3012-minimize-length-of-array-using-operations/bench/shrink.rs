// LeetCode #3012: Minimize Length of Array Using Operations -- the bench
// twin of shrink.kara: 1 when some value is not a multiple of the
// smallest, else the smallest's copies paired off.

fn minimum_array_length(nums: &[i64]) -> i64 {
    let m = *nums.iter().min().unwrap();
    if nums.iter().any(|&x| x % m != 0) {
        return 1;
    }
    let copies = nums.iter().filter(|&&x| x == m).count() as i64;
    (copies + 1) / 2
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn main() {
    let (count, n, rounds) = (100i64, 100000i64, 5i64);
    let mut seed = 3012;
    let mut cases: Vec<Vec<i64>> = Vec::new();
    for c in 0..count {
        let base = 1 + next_random(&mut seed) % 1000;
        let mut nums: Vec<i64> = (0..n).map(|_| base * (1 + next_random(&mut seed) % 1000)).collect();
        if c % 2 == 1 {
            let at = (next_random(&mut seed) % n) as usize;
            nums[at] = base * 1000 + 1;
        }
        cases.push(nums);
    }
    let mut check = 0;
    for round in 0..rounds {
        for nums in &cases {
            check = (check * 31 + minimum_array_length(nums) + round) % 1000000007;
        }
    }
    println!("{} arrays of {} values, {} rounds: checksum {}", count, n, rounds, check);
}
