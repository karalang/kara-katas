// LeetCode #2579: Count Total Number of Colored Cells -- the ★ arm's
// closed form, benched; mirrors cells.kara.

fn colored_cells(n: i64) -> i64 {
    2 * n * (n - 1) + 1
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn main() {
    let mut seed = 2579;
    let mut check: i64 = 0;
    for _ in 0..20000000 {
        let hi = next_random(&mut seed);
        let n = hi * 32768 % 100000 + next_random(&mut seed) % 2 + 1;
        check = (check * 31 + colored_cells(n)) % 1000000007;
    }
    println!("20000000 values of n to 10^5: checksum {}", check);
}
