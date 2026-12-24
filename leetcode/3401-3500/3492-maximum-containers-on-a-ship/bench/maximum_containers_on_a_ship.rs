// LeetCode #3492 bench -- Rust: the star arm (the
// closed form min(n * n, max_weight / w)) on
// 5,000,000 random queries (n in 1..=1000, w in
// 1..=1000, max_weight = 1 + 30517 * r for a draw r
// in 0..32767, so up to 999950540) from the LCG
// (seed 3492). Generation is inside the timed
// region. The checksum folds in each answer.

fn max_containers(n: i64, w: i64, max_weight: i64) -> i64 {
    (n * n).min(max_weight / w)
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn main() {
    let mut seed: i64 = 3492;
    let mut check: i64 = 0;
    for _case in 0..5000000 {
        let n = 1 + next_random(&mut seed) % 1000;
        let w = 1 + next_random(&mut seed) % 1000;
        let max_weight = 1 + next_random(&mut seed) * 30517;
        check = (check * 131 + max_containers(n, w, max_weight))
            % 1000000007;
    }
    println!("5000000 random cases: checksum {}", check);
}
