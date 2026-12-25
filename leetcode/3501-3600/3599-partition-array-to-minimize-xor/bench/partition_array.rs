// Bench for LeetCode #3599: the star arm on
// 8 cases generated in the loop. Each case
// is an array of n = 250 (the constraint
// ceiling) partitioned into k = 75 parts,
// values uniform in 1..1000000000 from the
// LCG seeded 3599 -- state = (state *
// 1103515245 + 12345) % 2147483648, draw =
// state / 65536 -- two draws combined as
// 1 + (d1 * 32768 + d2) % 1000000000 so the
// values reach the ceiling range a single
// 15-bit draw cannot. Generation is inside
// the timed region for every
// implementation. The sink folds every
// answer as check = (check * 131 + ans + 2)
// % 1000000007 and prints "8 cases:
// checksum N".

fn min_xor(nums: &[i64], k: i64) -> i64 {
    let n = nums.len() as i64;
    if k < 1 || k > n {
        return -1;
    }
    let n = n as usize;
    let mut pref = vec![0i64; n + 1];
    for i in 0..n {
        pref[i + 1] = pref[i] ^ nums[i];
    }
    let inf: i64 = 2000000000;
    let mut prev = vec![inf; n + 1];
    prev[0] = 0;
    for part in 1..=(k as usize) {
        let mut cur = vec![inf; n + 1];
        for i in part..=n {
            let mut best = inf;
            for j in (part - 1)..i {
                let cand =
                    prev[j].max(pref[i] ^ pref[j]);
                best = best.min(cand);
            }
            cur[i] = best;
        }
        prev = cur;
    }
    prev[n]
}

fn main() {
    let mut state: i64 = 3599;
    let mut check: i64 = 0;
    for _case in 0..8 {
        let mut nums: Vec<i64> = Vec::new();
        for _i in 0..250 {
            state = (state * 1103515245 + 12345)
                % 2147483648;
            let d1 = state / 65536;
            state = (state * 1103515245 + 12345)
                % 2147483648;
            let d2 = state / 65536;
            nums.push(
                1 + (d1 * 32768 + d2) % 1000000000);
        }
        let ans = min_xor(&nums, 75);
        check = (check * 131 + ans + 2)
            % 1000000007;
    }
    println!("8 cases: checksum {}", check);
}
