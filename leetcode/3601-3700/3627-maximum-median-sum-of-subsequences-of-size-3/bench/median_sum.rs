// Bench for LeetCode #3627: the star
// arm on 20 queries, each 300000 values
// generated in the loop from the LCG
// seeded 3627 -- state = (state *
// 1103515245 + 12345) % 2147483648,
// draw = state / 65536 -- continuing
// across queries. Each value is 1 +
// (draw * 1000003) % 1000000000, one
// draw per value, spreading values over
// 1..10^9. Generation is inside the
// timed region for every
// implementation. The sink folds every
// answer as check = (check * 131 + got)
// % 1000000007 and prints "20 cases:
// checksum N".

fn median_sum(nums: &[i64]) -> i64 {
    if nums.len() % 3 != 0 {
        return 0;
    }
    let mut sorted: Vec<i64> = nums.to_vec();
    sorted.sort();
    let mut ans: i64 = 0;
    let mut i = nums.len() / 3;
    while i < nums.len() {
        ans += sorted[i];
        i += 2;
    }
    ans
}

fn next_random(state: &mut i64) -> i64 {
    *state = (*state * 1103515245 + 12345)
        % 2147483648;
    *state / 65536
}

fn main() {
    let mut state: i64 = 3627;
    let mut check: i64 = 0;
    for _q in 0..20 {
        let mut nums: Vec<i64> =
            Vec::with_capacity(300000);
        for _i in 0..300000 {
            let r = next_random(&mut state);
            nums.push(1
                + (r * 1000003) % 1000000000);
        }
        check = (check * 131
            + median_sum(&nums)) % 1000000007;
    }
    println!("20 cases: checksum {}", check);
}
