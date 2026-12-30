// Bench for LeetCode #3711: the star arm
// on 200 cases generated in the loop, each
// 5000 transactions uniform in -1000..1000
// from the LCG seeded 3711 (state =
// (state * 1103515245 + 12345) %
// 2147483648, draw = state / 65536),
// continuing across cases. Each case runs
// the regret greedy with a min-heap of
// taken transactions; generation is inside
// the timed region for every
// implementation. The sink folds each
// answer with fold(check, ans) =
// (check * 131 + ans) % 1000000007 and
// prints "200 cases: checksum N".
//

use std::cmp::Reverse;
use std::collections::BinaryHeap;

fn max_transactions(
        transactions: &[i64]) -> i64 {
    let mut balance: i64 = 0;
    let mut taken: BinaryHeap<Reverse<i64>> =
        BinaryHeap::new();
    let mut count: i64 = 0;
    for x in transactions.iter() {
        balance += *x;
        taken.push(Reverse(*x));
        count += 1;
        if balance < 0 {
            let worst = taken.pop().unwrap().0;
            balance -= worst;
            count -= 1;
        }
    }
    count
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345)
        % 2147483648;
    *seed / 65536
}

fn main() {
    let mut seed: i64 = 3711;
    let mut check: i64 = 0;
    for _case in 0..200 {
        let mut transactions: Vec<i64> =
            Vec::new();
        for _t in 0..5000 {
            transactions.push(
                next_random(&mut seed) % 2001
                - 1000);
        }
        check = (check * 131
            + max_transactions(&transactions))
            % 1000000007;
    }
    println!("200 cases: checksum {}", check);
}
