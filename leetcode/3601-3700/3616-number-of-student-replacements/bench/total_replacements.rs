// Bench for LeetCode #3616: the
// star arm on 50 queries, each an
// array of 100000 ranks generated
// in the loop from the LCG seeded
// 3616 -- state = (state *
// 1103515245 + 12345) % 2147483648,
// draw = state / 65536 --
// continuing across queries, each
// rank drawn as draw % 100000 + 1.
// Generation is inside the timed
// region for every implementation.
// The sink folds every answer as
// check = (check * 131 + ans + 1) %
// 1000000007 and prints "50 cases:
// checksum N".

fn total_replacements(ranks: &[i64]) -> i64 {
    if ranks.is_empty() {
        return 0;
    }
    let mut state = (ranks[0], 0i64);
    for &x in &ranks[1..] {
        if x < state.0 {
            state = (x, state.1 + 1);
        }
    }
    state.1
}

fn next_random(state: &mut i64) -> i64 {
    *state = (*state * 1103515245 + 12345)
        % 2147483648;
    *state / 65536
}

fn main() {
    let mut state: i64 = 3616;
    let mut check: i64 = 0;
    for _q in 0..50 {
        let mut ranks: Vec<i64> =
            Vec::with_capacity(100000);
        for _i in 0..100000 {
            ranks.push(
                next_random(&mut state)
                    % 100000 + 1);
        }
        check = (check * 131
            + total_replacements(&ranks) + 1)
            % 1000000007;
    }
    println!("50 cases: checksum {}", check);
}
