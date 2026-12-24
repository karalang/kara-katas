// LeetCode #3468 bench -- Rust: the star arm (the
// feasible shifts are the intersection of the per-bound
// shift intervals, folded to its two ends) on 10 random
// cases of n = 100000 (the constraint maximum) from the
// LCG. Each case draws a slack base in 0..49999, then
// per position an original value near 5 * 10^8 and a
// bound around it with slack base + 0..99 on each side,
// so the answer is about twice the base. The checksum
// folds in each answer.

fn count_arrays(original: &[i64], bounds: &[Vec<i64>]) -> i64 {
    let (lo, hi) = original.iter().zip(bounds.iter()).fold(
        (-1000000000000i64, 1000000000000i64),
        |(lo, hi), (x, b)| (lo.max(b[0] - x), hi.min(b[1] - x)),
    );
    (hi - lo + 1).max(0)
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn main() {
    let mut seed: i64 = 3468;
    let mut check: i64 = 0;
    for _case in 0..10 {
        let base = next_random(&mut seed) % 50000;
        let mut original: Vec<i64> = Vec::new();
        let mut bounds: Vec<Vec<i64>> = Vec::new();
        for _i in 0..100000 {
            let x = 500000000 + next_random(&mut seed) % 1000000;
            original.push(x);
            let a = base + next_random(&mut seed) % 100;
            let c = base + next_random(&mut seed) % 100;
            bounds.push(vec![x - a, x + c]);
        }
        check = (check * 131 + count_arrays(&original, &bounds)) % 1000000007;
    }
    println!("10 random cases: checksum {}", check);
}
