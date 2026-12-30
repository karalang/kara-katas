// Bench for LeetCode #3653: the star
// arm on 120 cases generated in the
// loop. Each case has n = 1000 and
// q = 1000 (both at the constraint
// ceiling) drawn from the LCG seeded
// 3653 -- state = (state * 1103515245
// + 12345) % 2147483648, draw =
// state / 65536 -- continuing across
// cases. First nums, uniform in
// 1..10^9. Then each query: l uniform
// in 0..999, r uniform in l..999, k
// uniform in 1..16 (narrow strides, so
// a query hits a few dozen elements on
// average and the simulation does real
// work), v uniform in 1..100000.
// Generation is inside the timed
// region for every implementation.
// The sink folds every answer as
// check = (check * 131 + ans) %
// 1000000007 and prints "120 cases:
// checksum N".

fn xor_after_queries(nums: &[i64],
        queries: &[[i64; 4]]) -> i64 {
    if nums.is_empty() {
        return 0;
    }
    let mut a: Vec<i64> = nums.to_vec();
    for &[l, r, k, v] in queries {
        let mut idx = l;
        while idx <= r {
            a[idx as usize] =
                (a[idx as usize] * v) % 1000000007;
            idx += k;
        }
    }
    a.iter().fold(0i64, |acc, x| acc ^ x)
}

fn next_random(state: &mut i64) -> i64 {
    *state = (*state * 1103515245 + 12345)
        % 2147483648;
    *state / 65536
}

fn main() {
    let mut state: i64 = 3653;
    let mut check: i64 = 0;
    for _case in 0..120 {
        let mut nums: Vec<i64> = Vec::new();
        for _i in 0..1000 {
            nums.push(1
                + next_random(&mut state)
                    % 1000000000);
        }
        let mut queries: Vec<[i64; 4]> = Vec::new();
        for _j in 0..1000 {
            let l = next_random(&mut state) % 1000;
            let r = l + next_random(&mut state)
                % (1000 - l);
            let k = 1 + next_random(&mut state) % 16;
            let v = 1 + next_random(&mut state)
                % 100000;
            queries.push([l, r, k, v]);
        }
        let ans = xor_after_queries(&nums, &queries);
        check = (check * 131 + ans) % 1000000007;
    }
    println!("120 cases: checksum {}", check);
}
