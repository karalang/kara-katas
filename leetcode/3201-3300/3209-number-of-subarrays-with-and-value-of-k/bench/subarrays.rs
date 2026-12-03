// Mirror of subarrays.kara (the ★ arm) and its bench.

fn count_subarrays(nums: &[i64], k: i64) -> i64 {
    let mut ending: Vec<(i64, i64)> = Vec::new();
    let mut count = 0;
    for &x in nums.iter() {
        let mut next: Vec<(i64, i64)> = Vec::new();
        for &(value, starts) in ending.iter() {
            let v = value & x;
            if !next.is_empty() && next[next.len() - 1].0 == v {
                let last = next.len() - 1;
                next[last].1 += starts;
            } else {
                next.push((v, starts));
            }
        }
        if !next.is_empty() && next[next.len() - 1].0 == x {
            let last = next.len() - 1;
            next[last].1 += 1;
        } else {
            next.push((x, 1));
        }
        for &(value, starts) in next.iter() {
            if value == k {
                count += starts;
            }
        }
        ending = next;
    }
    count
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn main() {
    let mut seed = 3209;
    let mut arrays: Vec<Vec<i64>> = Vec::new();
    let mut ks: Vec<i64> = Vec::new();
    for _ in 0..4 {
        let nums: Vec<i64> = (0..100000).map(|_| 536870911 ^ (1 << (next_random(&mut seed) % 29))).collect();
        let start = (next_random(&mut seed) % 99990) as usize;
        let k = nums[start..start + 4].iter().fold(536870911, |a, &v| a & v);
        arrays.push(nums);
        ks.push(k);
    }
    let mut total: i64 = 0;
    let mut check: i64 = 0;
    for _ in 0..3 {
        for (t, nums) in arrays.iter().enumerate() {
            let count = count_subarrays(nums, ks[t]);
            total += count;
            check = (check * 31 + count) % 1000000007;
        }
    }
    println!("4 arrays of 100000 values, 3 rounds: count sum {}, checksum {}", total, check);
}
