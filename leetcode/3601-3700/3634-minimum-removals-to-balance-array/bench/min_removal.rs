// Bench for LeetCode #3634: the star
// arm on 10 queries, each at the
// constraint ceiling of n = 100000
// values, generated in the loop from
// the LCG seeded 3634 -- state = (state
// * 1103515245 + 12345) % 2147483648,
// draw = state / 65536 -- continuing
// across queries. Each query draws k =
// 1 + draw % 10 first, then the 100000
// values, each from two draws as 1 +
// (hi * 32768 + lo) % 1000000000, so
// values spread over the whole
// 1..1000000000 constraint range.
// Generation is inside the timed region
// for every implementation. The sink
// folds every answer as check = (check
// * 131 + got) % 1000000007 and prints
// "10 cases: checksum N".
//
//

fn min_removal(nums: &[i64], k: i64) -> i64 {
    if nums.is_empty() {
        return 0;
    }
    let mut sorted = nums.to_vec();
    sorted.sort();
    let n = sorted.len() as i64;
    let mut best: i64 = 0;
    let mut j: i64 = 0;
    for i in 0..n {
        if j < i {
            j = i;
        }
        while j < n
            && sorted[j as usize]
                <= k * sorted[i as usize]
        {
            j += 1;
        }
        if j - i > best {
            best = j - i;
        }
    }
    n - best
}

fn next_random(state: &mut i64) -> i64 {
    *state = (*state * 1103515245 + 12345)
        % 2147483648;
    *state / 65536
}

fn main() {
    let mut state: i64 = 3634;
    let mut check: i64 = 0;
    for _q in 0..10 {
        let k = 1 + next_random(&mut state) % 10;
        let mut nums =
            Vec::with_capacity(100000);
        for _i in 0..100000 {
            let hi = next_random(&mut state);
            let lo = next_random(&mut state);
            nums.push(
                1 + (hi * 32768 + lo)
                    % 1000000000,
            );
        }
        check = (check * 131
            + min_removal(&nums, k))
            % 1000000007;
    }
    println!("10 cases: checksum {}", check);
}
