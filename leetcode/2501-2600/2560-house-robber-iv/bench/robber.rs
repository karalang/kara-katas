// LeetCode #2560 bench, Rust: the ★ arm (a binary search on the
// capability, each test a greedy count) over 20 streets of 20000 houses,
// 3 passes.

fn robs(nums: &[i64], cap: i64) -> i64 {
    let mut count = 0;
    let mut i = 0;
    while i < nums.len() {
        if nums[i] <= cap {
            count += 1;
            i += 2;
        } else {
            i += 1;
        }
    }
    count
}

fn min_capability(nums: &[i64], k: i64) -> i64 {
    let mut lo = *nums.iter().min().unwrap();
    let mut hi = *nums.iter().max().unwrap();
    while lo < hi {
        let mid = lo + (hi - lo) / 2;
        if robs(nums, mid) >= k {
            hi = mid;
        } else {
            lo = mid + 1;
        }
    }
    lo
}

fn main() {
    let mut seed: i64 = 2560;
    let mut next_random = || {
        seed = (seed * 1103515245 + 12345) % 2147483648;
        seed / 65536
    };
    let streets: Vec<Vec<i64>> = (0..20)
        .map(|_| {
            (0..20000)
                .map(|_| {
                    let a = next_random();
                    (a * 32768 + next_random()) % 1000000000 + 1
                })
                .collect()
        })
        .collect();
    let n = streets.len() as i64;
    let mut check: i64 = 0;
    for pass in 0..3 {
        let start = check % n;
        let k = 2000 + pass * 3000;
        for i in 0..n {
            let a = min_capability(&streets[((start + i) % n) as usize], k);
            check = (check * 31 + a + pass) % 1000000007;
        }
    }
    println!("3 passes over 20 streets of 20000 houses: checksum {check}");
}
