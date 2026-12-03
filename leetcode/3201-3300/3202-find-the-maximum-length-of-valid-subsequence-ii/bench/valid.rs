// Mirror of valid.kara (the ★ arm) and its bench.

fn maximum_length(nums: &[i64], k: i64) -> i64 {
    let ku = k as usize;
    let mut best: Vec<Vec<i64>> = vec![vec![0; ku]; ku];
    let mut longest = 0;
    for &v in nums.iter() {
        let x = (v % k) as usize;
        for y in 0..ku {
            best[y][x] = best[x][y] + 1;
            longest = longest.max(best[y][x]);
        }
    }
    longest
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn main() {
    let mut seed = 3202;
    let mut arrays: Vec<Vec<i64>> = Vec::new();
    for _ in 0..4 {
        let nums: Vec<i64> = (0..1000).map(|_| 1 + (next_random(&mut seed) * 32768 + next_random(&mut seed)) % 10000000).collect();
        arrays.push(nums);
    }
    let mut total: i64 = 0;
    let mut check: i64 = 0;
    for _ in 0..12 {
        for nums in arrays.iter() {
            let length = maximum_length(nums, 1000);
            total += length;
            check = (check * 31 + length) % 1000000007;
        }
    }
    println!("4 arrays of 1000 values with k of 1000, 12 rounds: length sum {}, checksum {}", total, check);
}
