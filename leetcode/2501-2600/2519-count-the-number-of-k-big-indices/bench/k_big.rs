// LeetCode #2519 bench -- Rust: the star arm (coordinate
// compression plus a Fenwick tree in both directions) on
// 100 random cases from the LCG: 1..32768 elements each,
// k in 1..100, values 1..32768 (the LCG output range,
// shifted by one).

fn k_big_indices(nums: &[i64], k: i64) -> i64 {
    let n = nums.len();
    let mut distinct: Vec<i64> = nums.to_vec();
    distinct.sort();
    distinct.dedup();
    let ranks: Vec<i64> = nums
        .iter()
        .map(|x| distinct.binary_search(x).unwrap() as i64 + 1)
        .collect();
    let size = distinct.len() as i64;
    let mut left_ok: Vec<bool> = vec![false; n];
    let mut tree: Vec<i64> = vec![0; distinct.len() + 2];
    for i in 0..n {
        let mut total = 0;
        let mut j = ranks[i] - 1;
        while j > 0 {
            total += tree[j as usize];
            j -= j & -j;
        }
        left_ok[i] = total >= k;
        let mut j = ranks[i];
        while j <= size {
            tree[j as usize] += 1;
            j += j & -j;
        }
    }
    let mut tree: Vec<i64> = vec![0; distinct.len() + 2];
    let mut ans = 0;
    for i in (0..n).rev() {
        let mut total = 0;
        let mut j = ranks[i] - 1;
        while j > 0 {
            total += tree[j as usize];
            j -= j & -j;
        }
        if left_ok[i] && total >= k {
            ans += 1;
        }
        let mut j = ranks[i];
        while j <= size {
            tree[j as usize] += 1;
            j += j & -j;
        }
    }
    ans
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn main() {
    let mut seed: i64 = 2519;
    let mut check: i64 = 0;
    for _ in 0..100 {
        let n = 1 + next_random(&mut seed) % 32768;
        let k = 1 + next_random(&mut seed) % 100;
        let mut nums: Vec<i64> = Vec::new();
        for _ in 0..n {
            nums.push(1 + next_random(&mut seed));
        }
        let got = k_big_indices(&nums, k);
        check = (check * 131 + got) % 1000000007;
    }
    println!("100 random cases: checksum {}", check);
}
