// LeetCode #1954 bench: 10^6 calls of the ★ arm, each on the
// `neededApples` up to 10^15 the checksum so far picks.

fn apples(n: i64) -> i64 {
    // the apples on the square of half-side n
    2 * n * (n + 1) * (2 * n + 1)
}

fn minimum_perimeter(needed_apples: i64) -> i64 {
    // the least half-side whose square holds enough, by binary search
    let mut lo = 1;
    let mut hi = 100000;
    while lo < hi {
        let mid = (lo + hi) / 2;
        if apples(mid) >= needed_apples {
            hi = mid;
        } else {
            lo = mid + 1;
        }
    }
    8 * lo
}

fn main() {
    let mut check: i64 = 0;
    for _ in 0..1000000 {
        let needed = 1 + check * 1000003 % 1000000000000000;
        check = (check * 31 + minimum_perimeter(needed)) % 1000000007;
    }
    println!("1000000 calls: checksum {}", check);
}
