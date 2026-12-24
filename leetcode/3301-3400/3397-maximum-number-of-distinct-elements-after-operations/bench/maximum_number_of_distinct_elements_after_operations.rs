// LeetCode #3397 bench -- Rust: the star arm (sort, then assign each
// element the smallest free value in [v - k, v + k]) on
// 200 random arrays from the LCG: 20000 values in
// 0..32767 with k in 0..20 drawn per case. The checksum
// folds in each answer.

fn max_distinct_elements(nums: &[i64], k: i64) -> i64 {
    let mut a = nums.to_vec();
    a.sort();
    let mut prev: Option<i64> = None;
    let mut count = 0;
    for &v in &a {
        let lo = match prev {
            Some(p) => (v - k).max(p + 1),
            None => v - k,
        };
        if lo <= v + k {
            count += 1;
            prev = Some(lo);
        }
    }
    count
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn main() {
    let mut seed: i64 = 3397;
    let mut check: i64 = 0;
    for _ in 0..200 {
        let k = next_random(&mut seed) % 21;
        let nums: Vec<i64> = (0..20000).map(|_| next_random(&mut seed) % 32768).collect();
        check = (check * 131 + max_distinct_elements(&nums, k)) % 1000000007;
    }
    println!("200 random cases: checksum {}", check);
}
