// LeetCode #1959 bench: ten lists of 200 random counts up to 10^6 built
// once, then 400 calls of the ★ arm, each on the list and with the 1 to 25
// resizes the checksum so far picks.

fn min_space_wasted_k_resizing(nums: &[i64], k: i64) -> i64 {
    // `best[j][i]` is the least waste over the first `i` times in `j`
    // stretches, the last stretch grown backward with its largest and sum
    let n = nums.len();
    let k = k as usize;
    let unreachable = i64::MAX;
    let mut best: Vec<Vec<i64>> = vec![vec![unreachable; n + 1]; k + 2];
    best[0][0] = 0;
    for j in 1..k + 2 {
        for i in 1..n + 1 {
            let mut largest = 0;
            let mut sum = 0;
            let mut l = i;
            while l > 0 {
                l -= 1;
                largest = largest.max(nums[l]);
                sum += nums[l];
                if best[j - 1][l] != unreachable {
                    best[j][i] = best[j][i].min(best[j - 1][l] + largest * (i - l) as i64 - sum);
                }
            }
        }
    }
    let mut answer = unreachable;
    for j in 1..k + 2 {
        answer = answer.min(best[j][n]);
    }
    answer
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn main() {
    let mut seed = 1959;
    let mut lists: Vec<Vec<i64>> = Vec::new();
    for _ in 0..10 {
        let nums: Vec<i64> = (0..200).map(|_| {
            let a = next_random(&mut seed);
            let b = next_random(&mut seed);
            1 + (a * 32768 + b) % 1000000
        }).collect();
        lists.push(nums);
    }
    let mut check: i64 = 0;
    for _ in 0..400 {
        let k = 1 + check % 25;
        check = (check * 31 + min_space_wasted_k_resizing(&lists[(check % 10) as usize], k)) % 1000000007;
    }
    println!("400 calls: checksum {}", check);
}
