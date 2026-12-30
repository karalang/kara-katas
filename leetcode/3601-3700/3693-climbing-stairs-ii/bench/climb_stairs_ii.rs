// Bench for LeetCode #3693: the star arm on
// 20 cases generated in the loop. The LCG
// seeded 3693 -- state = (state * 1103515245 +
// 12345) % 2147483648, draw = state / 65536 --
// continues across cases, and each case is a
// staircase of 100000 steps, the constraint
// ceiling, each landing cost 1 + draw % 10000
// after one LCG step, so costs span the full
// 1..10000 range and the optimum mixes jump
// lengths to skip expensive steps. Each case
// runs the rolling three-value DP over the
// generated array; generation is inside the
// timed region for every implementation. The
// sink folds each answer as fold(check,
// answer), where fold(check, v) = (check *
// 131 + v) % 1000000007, and prints "20
// cases: checksum N".
//

fn climb_stairs_ii(n: i64, costs: &[i64])
        -> i64 {
    let steps = n.min(costs.len() as i64);
    if steps <= 0 {
        return 0;
    }
    let inf = i64::MAX / 4;
    let mut prev1: i64 = 0;
    let mut prev2: i64 = inf;
    let mut prev3: i64 = inf;
    for j in 1..=steps {
        let best = (prev1 + 1)
            .min((prev2 + 4).min(prev3 + 9));
        let cur = costs[(j - 1) as usize]
            + best;
        prev3 = prev2;
        prev2 = prev1;
        prev1 = cur;
    }
    prev1
}

fn fold(check: i64, val: i64) -> i64 {
    (check * 131 + val) % 1000000007
}

fn next_random(state: &mut i64) -> i64 {
    *state = (*state * 1103515245 + 12345)
        % 2147483648;
    *state / 65536
}

fn main() {
    let mut state: i64 = 3693;
    let mut check: i64 = 0;
    for _case in 0..20 {
        let mut costs: Vec<i64> = Vec::new();
        for _i in 0..100000 {
            costs.push(1
                + next_random(&mut state)
                    % 10000);
        }
        let ans = climb_stairs_ii(
            costs.len() as i64, &costs);
        check = fold(check, ans);
    }
    println!("20 cases: checksum {}", check);
}
