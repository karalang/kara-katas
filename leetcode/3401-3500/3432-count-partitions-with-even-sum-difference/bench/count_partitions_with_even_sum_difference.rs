// LeetCode #3432 bench -- Rust: the star arm
// (total parity by iterator sum) on 200 arrays
// from the LCG, each 25000 values in 1..100. The
// checksum folds in each answer. Generation is
// inside the timed region.

fn count_partitions(nums: &[i64]) -> i64 {
    let n = nums.len() as i64;
    if n < 2 {
        return 0;
    }
    if nums.iter().sum::<i64>() % 2 == 0 {
        n - 1
    } else {
        0
    }
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn main() {
    let mut seed: i64 = 3432;
    let mut check: i64 = 0;
    for _q in 0..200 {
        let mut nums: Vec<i64> = Vec::new();
        for _i in 0..25000 {
            nums.push(1 + next_random(&mut seed) % 100);
        }
        let got = count_partitions(&nums);
        check = (check * 131 + got) % 1000000007;
    }
    println!("200 queries: checksum {}", check);
}
