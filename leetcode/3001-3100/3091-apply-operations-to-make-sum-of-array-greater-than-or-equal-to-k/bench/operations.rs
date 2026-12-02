// LeetCode #3091 bench -- the ★ arm's mirror: every value x the copies
// may end at, x - 1 increases then ceil(k / x) - 1 duplicates.

fn min_operations(k: i64) -> i64 {
    (1..k + 1).map(|x| (x - 1) + (k + x - 1) / x - 1).min().unwrap()
}

fn main() {
    let top: i64 = 10000;
    let mut check: i64 = 0;
    for k in 1..top + 1 {
        check = (check * 31 + min_operations(k)) % 1000000007;
    }
    println!("every k from 1 to {}: checksum {}", top, check);
}
