// LeetCode #2593: Find Score of an Array After Marking All Elements --
// the ★ arm in Rust, benched: the same sorted indices and marks and the
// same workload as score.kara.

fn find_score(nums: &[i64]) -> i64 {
    let n = nums.len();
    let mut order: Vec<usize> = (0..n).collect();
    order.sort_by_key(|&i| (nums[i], i));
    let mut marked = vec![false; n + 2];
    let mut score = 0;
    for &i in order.iter() {
        if !marked[i + 1] {
            score += nums[i];
            marked[i] = true;
            marked[i + 1] = true;
            marked[i + 2] = true;
        }
    }
    score
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn wide(seed: &mut i64) -> i64 {
    let hi = next_random(seed);
    hi * 32768 + next_random(seed)
}

fn random_value(seed: &mut i64) -> i64 {
    wide(seed) % 1000000 + 1
}

fn main() {
    let mut seed = 2593;
    let mut arrays: Vec<Vec<i64>> = Vec::new();
    for _ in 0..4 {
        arrays.push((0..100000).map(|_| random_value(&mut seed)).collect());
    }
    let count = arrays.len();
    let mut check: i64 = 0;
    for pass in 0..30i64 {
        for a in 0..count {
            let at = (wide(&mut seed) % 100000) as usize;
            arrays[a][at] = random_value(&mut seed);
        }
        let start = (check % count as i64) as usize;
        for i in 0..count {
            check = (check * 31 + find_score(&arrays[(start + i) % count]) + pass) % 1000000007;
        }
    }
    println!("30 passes over 4 arrays of 100000 values: checksum {}", check);
}
