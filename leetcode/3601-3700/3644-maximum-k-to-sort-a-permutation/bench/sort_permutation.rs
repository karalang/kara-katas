// Bench for LeetCode #3644: the star arm on
// 20 queries, each at the constraint ceiling
// of n = 100000, generated in the loop from
// the LCG seeded 3644 -- state = (state *
// 1103515245 + 12345) % 2147483648, draw =
// state / 65536 -- continuing across queries.
// Each query first draws an aligned segment
// start lo = (draw % 12) * 8192, fills the
// identity permutation 0..99999, then
// Fisher-Yates shuffles only the segment
// lo..lo + 8191 (for i from 8191 down to 1,
// swap position lo + i with lo + j for j
// uniform in 0..i), so the permutation is
// sorted outside one aligned 8192 block and
// the misplaced values all share the block's
// high bits: the answer is lo itself on
// every query here, varying from 0 to 90112,
// rather than the 0 a full shuffle of
// 0..99999 would almost surely give. The
// star arm still scans all 100000 positions
// and folds roughly 8192 misplaced values
// per query. Generation is inside the timed
// region for every implementation. The sink
// folds every answer as check = (check * 131
// + ans) % 1000000007 and prints "20 cases:
// checksum N".
//

fn sort_permutation(nums: &[i64]) -> i64 {
    let mut ans: i64 = 0;
    let mut found = false;
    for i in 0..nums.len() as i64 {
        if nums[i as usize] != i {
            if found {
                ans &= nums[i as usize];
            } else {
                ans = nums[i as usize];
                found = true;
            }
        }
    }
    if found {
        ans
    } else {
        0
    }
}

fn next_random(state: &mut i64) -> i64 {
    *state = (*state * 1103515245 + 12345)
        % 2147483648;
    *state / 65536
}

fn main() {
    let mut state: i64 = 3644;
    let mut check: i64 = 0;
    for _q in 0..20 {
        let lo = (next_random(&mut state)
            % 12) * 8192;
        let mut nums: Vec<i64> =
            Vec::with_capacity(100000);
        for i in 0..100000 {
            nums.push(i);
        }
        let mut i: i64 = 8191;
        while i > 0 {
            let j = next_random(&mut state)
                % (i + 1);
            nums.swap((lo + i) as usize,
                (lo + j) as usize);
            i -= 1;
        }
        let got = sort_permutation(&nums);
        check = (check * 131 + got)
            % 1000000007;
    }
    println!("20 cases: checksum {}", check);
}
