// Bench for LeetCode #3648: the star arm's
// closed form -- ceil(n / (2k + 1)) *
// ceil(m / (2k + 1)) by ceiling division --
// (signed div_ceil is still unstable in
// Rust, so the helper spells it out) --
// answering 4000000 queries. Queries come
// from the LCG seeded 3648 (state = (state *
// 1103515245 + 12345) % 2147483648, draw =
// state / 65536): three draws a query give
// n and m in 1..1000 and k in 0..1000, the
// full constraint box, so both ceiling
// divisions do real work on every query and
// the serial LCG dependency keeps the loop
// from vectorizing away. The sink folds
// every answer as check = (check * 131 +
// ans) % 1000000007 and prints "4000000
// cases: checksum N".
//

fn ceil_div(a: i64, b: i64) -> i64 {
    (a + b - 1) / b
}

fn min_sensors(n: i64, m: i64, k: i64) -> i64 {
    let width = 2 * k + 1;
    ceil_div(n, width) * ceil_div(m, width)
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345)
        % 2147483648;
    *seed / 65536
}

fn main() {
    let mut seed: i64 = 3648;
    let mut check: i64 = 0;
    for _case in 0..4000000 {
        let n = 1 + next_random(&mut seed) % 1000;
        let m = 1 + next_random(&mut seed) % 1000;
        let k = next_random(&mut seed) % 1001;
        check = (check * 131
            + min_sensors(n, m, k)) % 1000000007;
    }
    println!("4000000 cases: checksum {}", check);
}
