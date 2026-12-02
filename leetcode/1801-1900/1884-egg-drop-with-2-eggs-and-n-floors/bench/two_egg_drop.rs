// LeetCode #1884: Egg Drop With 2 Eggs and N Floors -- the bench in Rust:
// the same ★ algorithm and workload as two_egg_drop.kara.

fn two_egg_drop(n: i64) -> i64 {
    let mut k = 0;
    while k * (k + 1) / 2 < n {
        k += 1;
    }
    k
}

fn main() {
    let mut check: i64 = 0;
    for call in 0..10000000i64 {
        let n = 1 + (check * 7 + call) % 1000;
        check = (check * 31 + two_egg_drop(n)) % 1000000007;
    }
    println!("10000000 calls: checksum {check}");
}
