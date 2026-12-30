// Bench for LeetCode #3697: the star arm on
// 500000 cases generated in the loop. The
// LCG seeded 3697 -- state = (state *
// 1103515245 + 12345) % 2147483648, draw =
// state / 65536 -- continues across cases,
// and each case combines two draws as n = 1
// + (d1 * 32768 + d2) % 1000000000, so n
// ranges over the constraint span toward the
// 10^9 ceiling and most cases are nine-digit
// numbers with a mix of zero and non-zero
// digits. Each case peels digits from the
// right, pushes digit * place for each
// non-zero digit, and reverses into
// descending order; generation is inside the
// timed region for every implementation. The
// sink folds the answer length and then each
// component in order with fold(check, v) =
// (check * 131 + v) % 1000000007, and prints
// "500000 cases: checksum N".

fn decimal_representation(n: i64) -> Vec<i64> {
    let mut ans: Vec<i64> = Vec::new();
    let mut m = n;
    let mut place: i64 = 1;
    while m > 0 {
        let digit = m % 10;
        if digit != 0 {
            ans.push(digit * place);
        }
        m /= 10;
        place *= 10;
    }
    ans.reverse();
    ans
}

fn next_random(state: &mut i64) -> i64 {
    *state = (*state * 1103515245 + 12345)
        % 2147483648;
    *state / 65536
}

fn main() {
    let mut state: i64 = 3697;
    let mut check: i64 = 0;
    for _case in 0..500000 {
        let n = 1
            + (next_random(&mut state) * 32768
                + next_random(&mut state))
                % 1000000000;
        let ans = decimal_representation(n);
        check = (check * 131 + ans.len() as i64)
            % 1000000007;
        for x in ans.iter() {
            check = (check * 131 + *x)
                % 1000000007;
        }
    }
    println!("500000 cases: checksum {}", check);
}
