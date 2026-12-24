// LeetCode #3431 bench -- Rust: the star arm (the
// two gate intervals, endpoints by position /
// rposition, locked gates tallied by enumerate /
// filter / count) on 200 arrays from the LCG, each
// 25000 values -- 1/2 in the first half, 2/3 in the
// second, so no 3 sits before a 1 and every answer
// is a real count -- with random locked bits. The
// checksum folds in each answer. Generation is
// inside the timed region.

fn min_unlocked_indices(nums: &[i64], locked: &[i64]) -> i64 {
    let n = nums.len() as i64;
    let first2 = nums.iter().position(|&x| x == 2).map(|i| i as i64).unwrap_or(n);
    let last1 = nums.iter().rposition(|&x| x == 1).map(|i| i as i64).unwrap_or(-1);
    let first3 = nums.iter().position(|&x| x == 3).map(|i| i as i64).unwrap_or(n);
    let last2 = nums.iter().rposition(|&x| x == 2).map(|i| i as i64).unwrap_or(-1);
    if first3 < last1 {
        return -1;
    }
    locked
        .iter()
        .enumerate()
        .filter(|&(i, &s)| {
            let i = i as i64;
            s == 1 && ((i >= first2 && i < last1) || (i >= first3 && i < last2))
        })
        .count() as i64
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn main() {
    let mut seed: i64 = 3431;
    let mut check: i64 = 0;
    for _q in 0..200 {
        let mut nums: Vec<i64> = Vec::new();
        let mut locked: Vec<i64> = Vec::new();
        for i in 0..25000 {
            if i < 12500 {
                nums.push(1 + next_random(&mut seed) % 2);
            } else {
                nums.push(2 + next_random(&mut seed) % 2);
            }
            locked.push(next_random(&mut seed) % 2);
        }
        let got = min_unlocked_indices(&nums, &locked);
        check = (check * 131 + got) % 1000000007;
    }
    println!("200 queries: checksum {}", check);
}
