// Bench for LeetCode #3658: the star
// arm on 5000000 random n in 1..=1000
// from the LCG seeded 3658 -- state =
// (state * 1103515245 + 12345) %
// 2147483648, draw = state / 65536, n
// = 1 + draw % 1000 -- continuing
// across cases, so n varies over the
// whole constraint range and no
// implementation can specialize the
// gcd to a constant. Each case forms
// the closed forms n * n and n * (n +
// 1) and takes their gcd; the work is
// the generation step, the two
// products, the gcd, and the sink
// fold, the same for every
// implementation. Generation is
// inside the timed region for every
// implementation. The sink folds
// every answer as check = (check *
// 131 + ans) % 1000000007 and prints
// "5000000 cases: checksum N". Rust
// has no i64 gcd in std, so the
// mirror runs Euclid's algorithm by
// hand, the same algorithm i64.gcd
// performs.

fn gcd(mut a: i64, mut b: i64) -> i64 {
    while b != 0 {
        let r = a % b;
        a = b;
        b = r;
    }
    a
}

fn gcd_of_odd_even_sums(n: i64) -> i64 {
    if n < 1 {
        return -1;
    }
    gcd(n * n, n * (n + 1))
}

fn next_random(state: &mut i64) -> i64 {
    *state = (*state * 1103515245 + 12345)
        % 2147483648;
    *state / 65536
}

fn main() {
    let mut state: i64 = 3658;
    let mut check: i64 = 0;
    for _case in 0..5000000 {
        let n = 1 + next_random(&mut state) % 1000;
        let ans = gcd_of_odd_even_sums(n);
        check = (check * 131 + ans) % 1000000007;
    }
    println!("5000000 cases: checksum {}", check);
}
