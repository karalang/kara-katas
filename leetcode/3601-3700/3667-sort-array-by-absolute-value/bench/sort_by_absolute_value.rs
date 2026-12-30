// Bench for LeetCode #3667: the star arm on
// 20000 cases generated in the loop. The
// LCG seeded 3667 -- state = (state *
// 1103515245 + 12345) % 2147483648 --
// continues across cases, and each case is
// 100 elements (the reported length
// ceiling), each element state % 201 - 100
// after one LCG step, so values span the
// whole reported -100..100 range and sign
// ties are frequent. Each case is sorted by
// the canonical key (abs(x), x) -- absolute
// value ascending, ties to the smaller
// value -- and every output element x folds
// into the sink as check = (check * 131 +
// (x + 100)) % 1000000007. Generation is
// inside the timed region for every
// implementation. Prints "20000 cases:
// checksum N".
//

fn main() {
    let mut state: i64 = 3667;
    let mut check: i64 = 0;
    for _case in 0..20000 {
        let mut nums: Vec<i64> = Vec::new();
        for _i in 0..100 {
            state = (state * 1103515245
                + 12345) % 2147483648;
            nums.push(state % 201 - 100);
        }
        nums.sort_by_key(|x| (x.abs(), *x));
        for x in nums.iter() {
            check = (check * 131 + (*x + 100))
                % 1000000007;
        }
    }
    println!("20000 cases: checksum {}", check);
}
