// Bench for LeetCode #3726: the star
// arm on 100000 cases generated in
// the loop, each a 15-digit n (first
// digit 1..9, each later digit zero
// with probability 1/4 in the draw,
// else 1..9), from the LCG seeded
// 3726 (state = (state * 1103515245 +
// 12345) % 2147483648, draw = state /
// 65536), continuing across cases.
// Each case runs the string filter:
// render n, keep non-'0' characters,
// parse back; generation is inside
// the timed region for every
// implementation. The sink folds each
// answer with fold(check, ans) =
// ((check * 131 + ans) % 1000000007 +
// 1000000007) % 1000000007 and prints
// "100000 cases: checksum N".
//
fn remove_zeros(n: i64) -> i64 {
    let s = n.to_string();
    let kept: String = s
        .chars()
        .filter(|c| *c != '0')
        .collect();
    kept.parse::<i64>().unwrap()
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345)
        % 2147483648;
    *seed / 65536
}

fn gen_n(digits: i64, seed: &mut i64)
        -> i64 {
    let mut n = 1 + next_random(seed) % 9;
    for _t in 1..digits {
        let r = next_random(seed);
        let mut d = 1 + r % 9;
        if r % 4 == 0 {
            d = 0;
        }
        n = n * 10 + d;
    }
    n
}

fn main() {
    let mut seed: i64 = 3726;
    let mut check: i64 = 0;
    for _case in 0..100000 {
        let n = gen_n(15, &mut seed);
        check = ((check * 131
            + remove_zeros(n)) % 1000000007
            + 1000000007) % 1000000007;
    }
    println!("100000 cases: checksum {}",
        check);
}
