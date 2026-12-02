// Mirror of good.kara's bench (the ★ arm).

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn maximum_length(nums: &[i64], k: usize) -> i64 {
    let n = nums.len();
    let mut longest: Vec<Vec<i64>> = vec![vec![1; k + 1]; n];
    let mut best = 0;
    for i in 0..n {
        for c in 0..=k {
            for p in 0..i {
                if nums[p] == nums[i] {
                    longest[i][c] = longest[i][c].max(longest[p][c] + 1);
                } else if c > 0 {
                    longest[i][c] = longest[i][c].max(longest[p][c - 1] + 1);
                }
            }
        }
        best = best.max(longest[i][k]);
    }
    best
}

fn main() {
    let mut seed: i64 = 3176;
    let mut arrays: Vec<Vec<i64>> = Vec::new();
    for t in 0..12 {
        let spread = 2 + 5 * t;
        arrays.push((0..500).map(|_| next_random(&mut seed) % spread).collect());
    }
    let mut total: i64 = 0;
    let mut check: i64 = 0;
    for nums in arrays.iter() {
        let best = maximum_length(nums, 25);
        total += best;
        check = (check * 31 + best) % 1000000007;
    }
    println!("12 arrays of 500 values, k = 25: length sum {}, checksum {}", total, check);
}
