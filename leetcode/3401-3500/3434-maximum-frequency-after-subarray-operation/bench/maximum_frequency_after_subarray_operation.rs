// LeetCode #3434 bench -- Rust: the star arm (one
// sweep, cnt[v] = max(cnt[v], cnt[k]) + 1 at each
// v != k, best gain recorded as cnt[v] - cnt[k])
// on 200 arrays from the LCG, each 25000 values in
// 1..5 with k in 1..5 drawn first, so source
// values compete and copies of k are lost inside
// converting subarrays. The checksum folds in each
// answer. Generation is inside the timed region.

fn max_frequency(nums: &[i64], k: i64) -> i64 {
    let mut cnt = [0i64; 51];
    let mut best_gain = 0;
    for &v in nums {
        if v == k {
            cnt[k as usize] += 1;
        } else {
            cnt[v as usize] = cnt[v as usize].max(cnt[k as usize]) + 1;
            best_gain = best_gain.max(cnt[v as usize] - cnt[k as usize]);
        }
    }
    cnt[k as usize] + best_gain
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn main() {
    let mut seed: i64 = 3434;
    let mut check: i64 = 0;
    for _q in 0..200 {
        let k = 1 + next_random(&mut seed) % 5;
        let mut nums: Vec<i64> = Vec::new();
        for _i in 0..25000 {
            nums.push(1 + next_random(&mut seed) % 5);
        }
        let got = max_frequency(&nums, k);
        check = (check * 131 + got) % 1000000007;
    }
    println!("200 queries: checksum {}", check);
}
