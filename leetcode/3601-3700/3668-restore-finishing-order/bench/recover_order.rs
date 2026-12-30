// Bench for LeetCode #3668: the star arm
// on 20000 cases generated in the loop.
// The LCG seeded 3668 -- state = (state *
// 1103515245 + 12345) % 2147483648 --
// steps once per case and continues
// across cases. Each case is a race of
// 100 participants (the constraint
// ceiling): the finishing order is
// order[i] = (i * 37 + offset) % 100 + 1
// with offset = state % 100 (37 is
// coprime to 100, so this is a
// permutation of 1..100), and the eight
// friends (the friends ceiling) are
// start, start + 11, ..., start + 77
// with start = 1 + (state / 100) % 20,
// strictly increasing as required. The
// star arm collects the friends into a
// set and filters the finishing order
// down to its members; every output
// element x folds into the sink as
// check = (check * 131 + x) %
// 1000000007. Generation is inside the
// timed region for every implementation.
// Prints "20000 cases: checksum N".
//

use std::collections::HashSet;

fn main() {
    let mut state: i64 = 3668;
    let mut check: i64 = 0;
    for _case in 0..20000 {
        state = (state * 1103515245
            + 12345) % 2147483648;
        let offset = state % 100;
        let start = 1 + (state / 100) % 20;
        let mut order: Vec<i64> = Vec::new();
        for i in 0..100 {
            order.push((i * 37 + offset)
                % 100 + 1);
        }
        let mut friends: Vec<i64> = Vec::new();
        for k in 0..8 {
            friends.push(start + 11 * k);
        }
        let friend_set: HashSet<i64> =
            friends.iter().copied().collect();
        let out: Vec<i64> = order
            .iter()
            .filter(|x| friend_set.contains(x))
            .copied()
            .collect();
        for x in out.iter() {
            check = (check * 131 + *x)
                % 1000000007;
        }
    }
    println!("20000 cases: checksum {}", check);
}
