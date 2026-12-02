// LeetCode #1911: Maximum Alternating Subsequence Sum --
// the bench in Rust: the ★ arm over 1000 calls, as max_alternating_sum.kara.

fn max_alternating_sum(nums: &[i64]) -> i64 {
    let mut even = 0i64;
    let mut odd = 0i64;
    for &x in nums.iter() {
        let next_even = even.max(odd + x);
        let next_odd = odd.max(even - x);
        even = next_even;
        odd = next_odd;
    }
    even
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn main() {
    let mut seed = 1911;
    let mut lists: Vec<Vec<i64>> = Vec::new();
    for _ in 0..20 {
        let mut nums: Vec<i64> = Vec::new();
        for _ in 0..100000 {
            nums.push(1 + next_random(&mut seed) % 100000);
        }
        lists.push(nums);
    }
    let mut check: i64 = 0;
    for i in 0..1000i64 {
        let best = max_alternating_sum(&lists[((check + i) % 20) as usize]);
        check = (check * 31 + best) % 1000000007;
    }
    println!("1000 calls: checksum {}", check);
}
