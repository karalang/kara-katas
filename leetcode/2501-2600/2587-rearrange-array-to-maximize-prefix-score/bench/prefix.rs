// LeetCode #2587: Rearrange Array to Maximize Prefix Score -- the ★ arm
// in Rust, benched: the same falling sort and the same workload as
// prefix.kara.

fn max_score(nums: &[i64]) -> i64 {
    let mut sorted = nums.to_vec();
    sorted.sort_by(|a, b| b.cmp(a));
    let mut sum = 0;
    let mut score = 0;
    for &x in sorted.iter() {
        sum += x;
        if sum <= 0 {
            break;
        }
        score += 1;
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
    wide(seed) % 2000001 - 1000000 - 2000
}

fn main() {
    let mut seed = 2587;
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
            check = (check * 31 + max_score(&arrays[(start + i) % count]) + pass) % 1000000007;
        }
    }
    println!("30 passes over 4 arrays of 100000 values: checksum {}", check);
}
