// Mirror of cost.kara (the ★ arm) and its bench.

fn maximum_total_cost(nums: &[i64]) -> i64 {
    let mut added = nums[0];
    let mut subtracted = i64::MIN;
    for &x in nums[1..].iter() {
        let next_added = added.max(subtracted) + x;
        subtracted = added - x;
        added = next_added;
    }
    added.max(subtracted)
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn main() {
    let mut seed = 3196;
    let mut arrays: Vec<Vec<i64>> = Vec::new();
    for _ in 0..20 {
        let nums: Vec<i64> = (0..100000).map(|_| (next_random(&mut seed) * 32768 + next_random(&mut seed)) % 2000000001 - 1000000000).collect();
        arrays.push(nums);
    }
    let mut total: i64 = 0;
    let mut check: i64 = 0;
    for _ in 0..25 {
        for nums in arrays.iter() {
            let cost = maximum_total_cost(nums);
            total += cost;
            check = (check * 31 + cost % 1000000007 + 1000000007) % 1000000007;
        }
    }
    println!("20 arrays of 100000 values, 25 rounds: cost sum {}, checksum {}", total, check);
}
