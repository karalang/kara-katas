// Bench for LeetCode #3654: the star
// arm on 120 cases generated in the
// loop. Each case has n = 25000 values
// drawn from the LCG seeded 3654 --
// state = (state * 1103515245 + 12345)
// % 2147483648, draw = state / 65536 --
// continuing across cases. The first
// draw of a case sets k = 500 + draw %
// 1000, so k varies between 500 and
// 1499 and no implementation can
// specialize the remainder operation to
// a constant divisor; each value is
// then 1 + draw % 1000000, which the
// draw's range caps at 32768. Answers
// land in the thousands to tens of
// thousands: the remainder table is
// small enough to stay hot, and the
// work is the per-element remainder and
// table fall, on top of the same
// generation loop every implementation
// runs. Generation is inside the timed
// region for every implementation. The
// sink folds every answer as check =
// (check * 131 + ans) % 1000000007 and
// prints "120 cases: checksum N".

fn min_array_sum(nums: &[i64], k: i64) -> i64 {
    if k < 1 {
        return -1;
    }
    let mut dp: Vec<i64> =
        vec![400000000000000; k as usize];
    dp[0] = 0;
    let mut cur: i64 = 0;
    for &x in nums {
        cur += x;
        let r = (cur % k) as usize;
        if dp[r] < cur {
            cur = dp[r];
        }
        dp[r] = cur;
    }
    cur
}

fn next_random(state: &mut i64) -> i64 {
    *state = (*state * 1103515245 + 12345)
        % 2147483648;
    *state / 65536
}

fn main() {
    let mut state: i64 = 3654;
    let mut check: i64 = 0;
    for _case in 0..120 {
        let k = 500 + next_random(&mut state) % 1000;
        let mut nums: Vec<i64> = Vec::new();
        for _i in 0..25000 {
            nums.push(
                1 + next_random(&mut state) % 1000000);
        }
        let ans = min_array_sum(&nums, k);
        check = (check * 131 + ans) % 1000000007;
    }
    println!("120 cases: checksum {}", check);
}
