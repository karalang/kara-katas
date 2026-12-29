// Bench for LeetCode #3639: the star
// arm on 10 queries, each at the
// constraint ceiling of n = 100000,
// generated in the loop from the LCG
// seeded 3639 -- state = (state *
// 1103515245 + 12345) % 2147483648,
// draw = state / 65536 -- continuing
// across queries. Each query draws k
// first, from two draws as 900000000
// + (hi * 32768 + lo) % 100000000, so
// k lies in 900000000..999999999,
// near the top of its constraint
// range, then builds order by taking
// positions from the two ends inward:
// at each step a draw chooses the
// leftmost or rightmost remaining
// position. Starring from the ends
// keeps the valid substrings growing
// slowly -- the unstarred middle is
// one interval -- so the answer lands
// near t = 10000 rather than at the
// first star, while the backward walk
// still un-stars about 90000
// positions per query. The string s
// is "a" repeated 100000 times, built
// once, since only its length
// matters. Generation is inside the
// timed region for every
// implementation. The sink folds
// every answer as check = (check *
// 131 + answer + 1) % 1000000007 and
// prints "10 cases: checksum N".
//

fn min_time(s: &str, order: &[i64], k: i64) -> i64 {
    let n = s.len() as i64;
    let total = n * (n + 1) / 2;
    if k > total {
        return -1;
    }
    let mut left: Vec<i64> = vec![0; n as usize];
    let mut right: Vec<i64> = vec![0; n as usize];
    for i in 0..n {
        left[i as usize] = i - 1;
        right[i as usize] = i + 1;
    }
    let mut valid = total;
    let mut ans = n - 1;
    let mut t = n - 1;
    while t > 0 {
        let i = order[t as usize];
        let l = left[i as usize];
        let r = right[i as usize];
        valid -= (i - l) * (r - i);
        if l >= 0 {
            right[l as usize] = r;
        }
        if r < n {
            left[r as usize] = l;
        }
        if valid >= k {
            ans = t - 1;
        } else {
            return ans;
        }
        t -= 1;
    }
    ans
}

fn next_random(state: &mut i64) -> i64 {
    *state = (*state * 1103515245 + 12345)
        % 2147483648;
    *state / 65536
}

fn main() {
    let s = "a".repeat(100000);
    let mut state: i64 = 3639;
    let mut check: i64 = 0;
    for _q in 0..10 {
        let hi = next_random(&mut state);
        let lo = next_random(&mut state);
        let k = 900000000
            + (hi * 32768 + lo) % 100000000;
        let mut order: Vec<i64> =
            Vec::with_capacity(100000);
        let mut left_end: i64 = 0;
        let mut right_end: i64 = 99999;
        for _t in 0..100000 {
            let side = next_random(&mut state) % 2;
            if side == 0 || left_end == right_end {
                order.push(left_end);
                left_end += 1;
            } else {
                order.push(right_end);
                right_end -= 1;
            }
        }
        let got = min_time(&s, &order, k);
        check = (check * 131 + got + 1)
            % 1000000007;
    }
    println!("10 cases: checksum {}", check);
}
