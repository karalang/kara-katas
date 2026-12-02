// LeetCode #2582: Pass the Pillow -- the ★ arm in Rust, benched: the same
// closed form and the same workload as pillow.kara.

fn pass_the_pillow(n: i64, time: i64) -> i64 {
    let crossings = time / (n - 1);
    let rest = time % (n - 1);
    if crossings % 2 == 0 {
        1 + rest
    } else {
        n - rest
    }
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn main() {
    let mut seed = 2582;
    let mut check: i64 = 0;
    for _ in 0..20000000 {
        let n = next_random(&mut seed) % 999 + 2;
        let time = next_random(&mut seed) % 1000 + 1;
        check = (check * 31 + pass_the_pillow(n, time)) % 1000000007;
    }
    println!("20000000 pairs of n and time to 1000: checksum {}", check);
}
