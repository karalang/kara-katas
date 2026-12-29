// Bench for LeetCode #3638: the star arm
// on 100 queries, each at the constraint
// ceiling of n = 100000, generated in the
// loop from the LCG seeded 3638 -- state
// = (state * 1103515245 + 12345) %
// 2147483648, draw = state / 65536 --
// continuing across queries. Each parcel
// weight is 1 + draw % 1000000, uniform
// in 1..1000000, inside the 1..1000000000
// constraint range, so shipments close
// every few parcels and the answer per
// query is in the tens of thousands.
// Generation is inside the timed region
// for every implementation. The sink
// folds every answer as check = (check *
// 131 + answer) % 1000000007 and prints
// "100 cases: checksum N".
//

fn max_balanced_shipments(weight: &[i64]) -> i64 {
    let mut ans: i64 = 0;
    let mut mx: Option<i64> = None;
    for x in weight.iter() {
        match mx {
            Some(m) if *x < m => {
                ans += 1;
                mx = None;
            }
            Some(m) => {
                mx = Some(m.max(*x));
            }
            None => {
                mx = Some(*x);
            }
        }
    }
    ans
}

fn next_random(state: &mut i64) -> i64 {
    *state = (*state * 1103515245 + 12345)
        % 2147483648;
    *state / 65536
}

fn main() {
    let mut state: i64 = 3638;
    let mut check: i64 = 0;
    for _q in 0..100 {
        let mut weight: Vec<i64> =
            Vec::with_capacity(100000);
        for _i in 0..100000 {
            weight.push(1
                + next_random(&mut state)
                    % 1000000);
        }
        let got =
            max_balanced_shipments(&weight);
        check = (check * 131 + got)
            % 1000000007;
    }
    println!("100 cases: checksum {}", check);
}
