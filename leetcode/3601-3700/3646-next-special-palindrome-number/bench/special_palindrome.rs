// Bench for LeetCode #3646: the star arm's
// enumeration precomputed once -- all 6986
// special palindromes of length at most 17,
// generated from every digit subset of 1..9
// with at most one odd digit, sorted and
// deduped -- then 800000 queries answered by
// binary search for the first special strictly
// greater than n. Queries come from the LCG
// seeded 3646 (state = (state * 1103515245 +
// 12345) % 2147483648, draw = state / 65536):
// four draws combine base-32768 into a value
// below 2^60, reduced modulo 10^15 + 1, so n
// ranges over the full constraint interval
// 0..10^15. Generation is inside the timed
// region for every implementation. The sink
// folds every answer as check = (check * 131
// + ans % 1000000007) % 1000000007 and prints
// "800000 cases: checksum N".
//

fn build_palindrome(half_value: i64,
    half_len: i64, middle: i64) -> i64
{
    let mut rev: i64 = 0;
    let mut t = half_value;
    while t > 0 {
        rev = rev * 10 + t % 10;
        t /= 10;
    }
    let mut value = half_value;
    if middle > 0 {
        value = value * 10 + middle;
    }
    let mut scale: i64 = 1;
    for _i in 0..half_len {
        scale *= 10;
    }
    value * scale + rev
}

fn generate_half(quotas: &mut [i64; 10],
    pos: i64, half_len: i64, half_value: i64,
    middle: i64, out: &mut Vec<i64>)
{
    if pos == half_len {
        out.push(build_palindrome(
            half_value, half_len, middle));
        return;
    }
    for d in 1..10usize {
        if quotas[d] > 0 {
            quotas[d] -= 1;
            generate_half(quotas, pos + 1,
                half_len,
                half_value * 10 + d as i64,
                middle, out);
            quotas[d] += 1;
        }
    }
}

fn subsets(digit: i64, sum: i64,
    odd_count: i64, middle: i64,
    quotas: &mut [i64; 10], out: &mut Vec<i64>)
{
    if digit == 10 {
        if sum >= 1 && odd_count <= 1 {
            generate_half(quotas, 0, sum / 2, 0,
                middle, out);
        }
        return;
    }
    subsets(digit + 1, sum, odd_count, middle,
        quotas, out);
    if sum + digit <= 17
        && (digit % 2 == 0 || odd_count == 0)
    {
        quotas[digit as usize] = digit / 2;
        let mut next_middle = middle;
        if digit % 2 == 1 {
            next_middle = digit;
        }
        subsets(digit + 1, sum + digit,
            odd_count + digit % 2, next_middle,
            quotas, out);
        quotas[digit as usize] = 0;
    }
}

fn all_special() -> Vec<i64> {
    let mut out: Vec<i64> = Vec::new();
    let mut quotas = [0i64; 10];
    subsets(1, 0, 0, 0, &mut quotas, &mut out);
    out.sort();
    out.dedup();
    out
}

fn next_random(state: &mut i64) -> i64 {
    *state = (*state * 1103515245 + 12345)
        % 2147483648;
    *state / 65536
}

fn main() {
    let specials = all_special();
    let mut state: i64 = 3646;
    let mut check: i64 = 0;
    for _q in 0..800000 {
        let mut value: i64 = 0;
        for _i in 0..4 {
            value = value * 32768
                + next_random(&mut state);
        }
        let n = value % 1000000000000001;
        let mut lo: usize = 0;
        let mut hi: usize = specials.len();
        while lo < hi {
            let mid = (lo + hi) / 2;
            if specials[mid] <= n {
                lo = mid + 1;
            } else {
                hi = mid;
            }
        }
        let ans = specials[lo];
        check = (check * 131 + ans % 1000000007)
            % 1000000007;
    }
    println!("800000 cases: checksum {}", check);
}
