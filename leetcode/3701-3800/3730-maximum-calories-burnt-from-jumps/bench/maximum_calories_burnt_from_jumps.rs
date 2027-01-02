// Bench for LeetCode #3730: the star
// arm on 5000 cases generated in the
// loop, each 128 block heights in
// 1..100000, from the LCG seeded 3730
// (state = (state * 1103515245 +
// 12345) % 2147483648, draw = state /
// 65536), continuing across cases.
// Each case sorts a copy and
// alternates largest/smallest
// remaining from the ground;
// generation is inside the timed
// region for every implementation.
// The sink folds each answer with
// fold(check, ans) = ((check * 131 +
// ans) % 1000000007 + 1000000007) %
// 1000000007 and prints "5000 cases:
// checksum N".

fn max_calories_burnt(heights: &[i64]) -> i64 {
    let mut a = heights.to_vec();
    a.sort();
    let mut lo: i64 = 0;
    let mut hi = a.len() as i64 - 1;
    let mut prev: i64 = 0;
    let mut total: i64 = 0;
    let mut take_max = true;
    while lo <= hi {
        let cur = if take_max {
            let c = a[hi as usize];
            hi -= 1;
            c
        } else {
            let c = a[lo as usize];
            lo += 1;
            c
        };
        let diff = prev - cur;
        total += diff * diff;
        prev = cur;
        take_max = !take_max;
    }
    total
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345)
        % 2147483648;
    *seed / 65536
}

fn main() {
    let mut seed: i64 = 3730;
    let mut check: i64 = 0;
    for _case in 0..5000 {
        let mut heights: Vec<i64> = Vec::new();
        for _t in 0..128 {
            heights.push(
                1 + next_random(&mut seed)
                    % 100000);
        }
        check = ((check * 131
            + max_calories_burnt(&heights))
            % 1000000007 + 1000000007)
            % 1000000007;
    }
    println!("5000 cases: checksum {}",
        check);
}
