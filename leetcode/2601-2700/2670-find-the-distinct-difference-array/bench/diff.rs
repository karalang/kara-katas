// LeetCode #2670: Find the Distinct Difference Array -- the ★ arm in Rust,
// benched: every count taken first, then a walk forward adding to the
// prefix at a first sight and taking from the suffix at a last; the same
// workload as diff.kara.

fn distinct_difference_array(nums: &[i64]) -> Vec<i64> {
    let mut left = vec![0i64; 51];
    for &x in nums {
        left[x as usize] += 1;
    }
    let mut suffix = left.iter().filter(|&&c| c > 0).count() as i64;
    let mut seen = vec![false; 51];
    let mut prefix = 0i64;
    let mut diff = Vec::new();
    for &x in nums {
        let x = x as usize;
        if !seen[x] {
            seen[x] = true;
            prefix += 1;
        }
        left[x] -= 1;
        if left[x] == 0 {
            suffix -= 1;
        }
        diff.push(prefix - suffix);
    }
    diff
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn place(seed: &mut i64, n: i64) -> usize {
    let a = next_random(seed);
    let b = next_random(seed);
    ((a * 32768 + b) % n) as usize
}

fn main() {
    let n = 200000i64;
    let mut seed = 2670i64;
    let mut nums: Vec<i64> = (0..n).map(|_| next_random(&mut seed) % 50 + 1).collect();
    let mut check: i64 = 0;
    for pass in 0..600i64 {
        for _ in 0..100 {
            let i = place(&mut seed, n);
            nums[i] = next_random(&mut seed) % 50 + 1;
        }
        let diff = distinct_difference_array(&nums);
        let total: i64 = diff.iter().sum();
        check = (check * 1009 + total + 10000000 + pass) % 1000000007;
        for j in (0..n as usize).step_by(1000) {
            check = (check * 31 + diff[j] + 100) % 1000000007;
        }
    }
    println!("600 passes over 200000 numbers: checksum {}", check);
}
