// Bench for LeetCode #3723: the star
// arm on 300 cases generated in the
// loop, each num in 2000..8000 then sum
// in 1..30000, from the LCG seeded 3723
// (state = (state * 1103515245 + 12345)
// % 2147483648, draw = state / 65536),
// continuing across cases. Each case
// builds the count-form answer (9s, at
// most one partial digit, zeros, or ""
// when sum > 9 * num); generation is
// inside the timed region for every
// implementation. The sink folds each
// answer string with fold_str
// (fold(check, len), then fold(acc,
// code) per character, fold(c, v) =
// (c * 131 + v) % 1000000007) and prints
// "300 cases: checksum N".
//
fn maximize_sum_of_squares_of_digits(
        num: i64, sum: i64) -> String {
    if sum < 0 || sum > 9 * num {
        return String::new();
    }
    let nines = sum / 9;
    let rem = sum % 9;
    let mut zeros = num - nines;
    let mut out = "9".repeat(nines as usize);
    if rem > 0 {
        out.push((b'0' + rem as u8) as char);
        zeros -= 1;
    }
    out.push_str(&"0".repeat(zeros as usize));
    out
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345)
        % 2147483648;
    *seed / 65536
}

fn main() {
    let mut seed: i64 = 3723;
    let mut check: i64 = 0;
    for _case in 0..300 {
        let num = 2000 + next_random(&mut seed) % 6001;
        let sum = 1 + next_random(&mut seed) % 30000;
        let ans = maximize_sum_of_squares_of_digits(
            num, sum);
        check = (check * 131 + ans.len() as i64)
            % 1000000007;
        for c in ans.bytes() {
            check = (check * 131 + c as i64)
                % 1000000007;
        }
    }
    println!("300 cases: checksum {}", check);
}
