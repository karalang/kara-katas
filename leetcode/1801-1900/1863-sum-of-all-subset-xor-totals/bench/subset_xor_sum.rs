// LeetCode #1863: Sum of All Subset XOR Totals -- the bench in Rust: the
// same ★ algorithm and workload as subset_xor_sum.kara.

fn subset_xor_sum(nums: &[i64]) -> i64 {
    let mut any = 0;
    for &x in nums {
        any |= x;
    }
    any << (nums.len() - 1)
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn main() {
    let mut seed = 1863;
    let mut lists: Vec<Vec<i64>> = Vec::new();
    for _ in 0..1000 {
        let n = 1 + next_random(&mut seed) % 12;
        let v: Vec<i64> = (0..n).map(|_| 1 + next_random(&mut seed) % 20).collect();
        lists.push(v);
    }
    let mut check: i64 = 0;
    for call in 0..20000000i64 {
        let k = ((check * 7 + call) % 1000) as usize;
        check = (check * 31 + subset_xor_sum(&lists[k])) % 1000000007;
    }
    println!("20000000 calls: checksum {}", check);
}
