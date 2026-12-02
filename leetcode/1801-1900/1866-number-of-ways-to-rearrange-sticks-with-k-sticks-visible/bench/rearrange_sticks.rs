// LeetCode #1866: Number of Ways to Rearrange Sticks With K Sticks Visible
// -- the bench in Rust: the same ★ algorithm and workload as
// rearrange_sticks.kara.

const MOD: i64 = 1000000007;

fn rearrange_sticks(n: i64, k: i64) -> i64 {
    let k = k as usize;
    let mut ways = vec![0i64; k + 1];
    ways[0] = 1;
    for i in 1..=n {
        for j in (1..=k).rev() {
            ways[j] = (ways[j - 1] + (i - 1) * ways[j]) % MOD;
        }
        ways[0] = 0;
    }
    ways[k]
}

fn main() {
    let mut check: i64 = 0;
    for call in 0..600i64 {
        let r = check * 7 + call;
        let n = 500 + r % 501;
        let k = 1 + r % n;
        check = (check * 31 + rearrange_sticks(n, k)) % 1000000007;
    }
    println!("600 calls: checksum {}", check);
}
