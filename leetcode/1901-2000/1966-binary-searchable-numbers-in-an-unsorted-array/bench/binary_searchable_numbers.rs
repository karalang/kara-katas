// LeetCode #1966 bench -- Rust: the star arm (prefix-max and
// suffix-min arrays) on 100 rounds of 50000-element block-shuffled
// permutations from the LCG: blocks of 16 consecutive values, each
// block Fisher-Yates shuffled within itself, so the value ranges
// increase block by block. A purely shuffled permutation of this
// size almost always has no searchable number at all (the expected
// count is about 2 / n), so the block structure is what keeps the
// per-round count substantial and varying.
fn binary_searchable_numbers(nums: &[i64]) -> i64 {
    let n = nums.len();
    if n == 0 {
        return 0;
    }
    let mut prefix_max: Vec<i64> = vec![0; n];
    let mut suffix_min: Vec<i64> = vec![0; n];
    for i in 0..n {
        if i == 0 || nums[i] > prefix_max[i - 1] {
            prefix_max[i] = nums[i];
        } else {
            prefix_max[i] = prefix_max[i - 1];
        }
    }
    for i in (0..n).rev() {
        if i == n - 1 || nums[i] < suffix_min[i + 1] {
            suffix_min[i] = nums[i];
        } else {
            suffix_min[i] = suffix_min[i + 1];
        }
    }
    let mut count: i64 = 0;
    for i in 0..n {
        if prefix_max[i] == nums[i] && suffix_min[i] == nums[i] {
            count += 1;
        }
    }
    count
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn bench_case(seed: &mut i64, n: i64) -> Vec<i64> {
    let mut a: Vec<i64> = (0..n).map(|i| i - n / 2).collect();
    let mut start: i64 = 0;
    while start < n {
        let end = std::cmp::min(start + 16, n);
        for i in (start + 1..end).rev() {
            let j = start + next_random(seed) % (i - start + 1);
            a.swap(i as usize, j as usize);
        }
        start = end;
    }
    a
}

fn main() {
    let mut seed: i64 = 1966;
    let mut check: i64 = 0;
    for _ in 0..100 {
        let got = binary_searchable_numbers(&bench_case(&mut seed, 50000));
        check = (check * 131 + got) % 1000000007;
    }
    println!("100 rounds of 50000 block-shuffled: checksum {}", check);
}
