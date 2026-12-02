// LeetCode #1929: Concatenation of Array -- bench: the ★ arm over 20 lists of
// 1000 numbers built once, 1000000 calls

fn get_concatenation(nums: &[i64]) -> Vec<i64> {
    let mut ans = nums.to_vec();
    ans.extend(nums.iter());
    ans
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn main() {
    let mut seed = 1929;
    let mut lists: Vec<Vec<i64>> = Vec::new();
    for _ in 0..20 {
        lists.push((0..1000).map(|_| 1 + next_random(&mut seed) % 1000).collect());
    }
    let mut check: i64 = 0;
    for i in 0..1000000i64 {
        let ans = get_concatenation(&lists[((check + i) % 20) as usize]);
        check = (check * 31 + ans[((check + 7 * i) % 2000) as usize]) % 1000000007;
    }
    println!("1000000 calls: checksum {}", check);
}
