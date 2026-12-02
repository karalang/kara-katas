// LeetCode #3152 -- the ★ arm in Rust: the adjacent pairs that share a
// parity counted by prefix, and a query asks whether the count over its
// pairs is 0.

fn is_array_special(nums: &[i64], queries: &[[usize; 2]]) -> Vec<bool> {
    let n = nums.len();
    let mut bad = vec![0i64; n];
    for i in 1..n {
        bad[i] = bad[i - 1] + if nums[i] % 2 == nums[i - 1] % 2 { 1 } else { 0 };
    }
    queries.iter().map(|q| bad[q[1]] == bad[q[0]]).collect()
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn draw(top: i64, seed: &mut i64) -> i64 {
    let a = next_random(seed);
    let b = next_random(seed);
    (a * 32768 + b) % top
}

fn main() {
    let mut seed = 3152i64;
    let mut cases: Vec<(Vec<i64>, Vec<[usize; 2]>)> = Vec::new();
    for &breaks in [10i64, 100, 1000, 10000].iter() {
        let mut nums: Vec<i64> = Vec::new();
        for i in 0..100000usize {
            let mut v = 1 + draw(100000, &mut seed);
            if i > 0 && ((v % 2 != nums[i - 1] % 2) != (draw(breaks, &mut seed) != 0)) {
                v = if v > 1 { v - 1 } else { 2 };
            }
            nums.push(v);
        }
        let queries: Vec<[usize; 2]> = (0..100000)
            .map(|_| {
                let from = draw(100000, &mut seed);
                [from as usize, (from + draw(1000, &mut seed)).min(99999) as usize]
            })
            .collect();
        cases.push((nums, queries));
    }
    let mut special = 0i64;
    let mut check = 0i64;
    for _ in 0..25 {
        for (nums, queries) in cases.iter() {
            for (i, a) in is_array_special(nums, queries).into_iter().enumerate() {
                if a {
                    special += 1;
                    check = (check * 31 + i as i64) % 1000000007;
                }
            }
        }
    }
    println!("4 arrays of 100000 values with 100000 queries, 25 rounds: {special} special, checksum {check}");
}
