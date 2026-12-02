// LeetCode #2592: Maximize Greatness of an Array -- the ★ arm in Rust,
// benched: the same sort and two pointers and the same workload as
// greatness.kara.

fn maximize_greatness(nums: &[i64]) -> i64 {
    let mut sorted = nums.to_vec();
    sorted.sort();
    let mut j = 0;
    for i in 0..sorted.len() {
        if sorted[i] > sorted[j] {
            j += 1;
        }
    }
    j as i64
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
    wide(seed) % 1000
}

fn main() {
    let mut seed = 2592;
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
            check = (check * 31 + maximize_greatness(&arrays[(start + i) % count]) + pass) % 1000000007;
        }
    }
    println!("30 passes over 4 arrays of 100000 values: checksum {}", check);
}
