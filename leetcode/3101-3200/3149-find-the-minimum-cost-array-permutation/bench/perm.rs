// LeetCode #3149 -- the ★ arm in Rust: a table over (the set placed,
// the last placed), filled from the full set down, holds the least cost
// of finishing the cycle back to 0; the answer is read off from 0, each
// time taking the smallest next value that keeps the least.

fn find_permutation(nums: &[i64]) -> Vec<i64> {
    let n = nums.len();
    let full = (1usize << n) - 1;
    let none = i64::MAX;
    let mut finish = vec![none; (1 << n) * n];
    for last in 0..n {
        finish[full * n + last] = (last as i64 - nums[0]).abs();
    }
    for mask in (1..full).rev() {
        if mask & 1 == 0 {
            continue;
        }
        for last in 0..n {
            if (mask >> last) & 1 == 0 {
                continue;
            }
            let mut least = none;
            for next in 0..n {
                if (mask >> next) & 1 == 0 {
                    least = least.min((last as i64 - nums[next]).abs() + finish[(mask | (1 << next)) * n + next]);
                }
            }
            finish[mask * n + last] = least;
        }
    }
    let mut perm: Vec<i64> = vec![0];
    let mut mask = 1usize;
    let mut last = 0usize;
    while mask != full {
        for next in 0..n {
            if (mask >> next) & 1 == 0
                && (last as i64 - nums[next]).abs() + finish[(mask | (1 << next)) * n + next] == finish[mask * n + last]
            {
                perm.push(next as i64);
                mask |= 1 << next;
                last = next;
                break;
            }
        }
    }
    perm
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn shuffled(n: i64, seed: &mut i64) -> Vec<i64> {
    let mut out: Vec<i64> = (0..n).collect();
    let mut i = n;
    while i > 1 {
        let j = next_random(seed) % i;
        i -= 1;
        out.swap(i as usize, j as usize);
    }
    out
}

fn main() {
    let mut seed = 3149i64;
    let cases: Vec<Vec<i64>> = (0..40).map(|_| shuffled(14, &mut seed)).collect();
    let mut check = 0i64;
    for nums in cases.iter() {
        for v in find_permutation(nums) {
            check = (check * 31 + v) % 1000000007;
        }
    }
    println!("40 permutations of 14: checksum {check}");
}
