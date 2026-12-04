// LeetCode #3392 bench -- mirrors three.kara: every run of three values
// from `windows(3)`, kept when twice the sum of the first and third
// equals the middle one.

fn count_subarrays(nums: &[i64]) -> i64 {
    nums.windows(3).filter(|w| 2 * (w[0] + w[2]) == w[1]).count() as i64
}

// ---- the bench --------------------------------------------------------

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn main() {
    // 100 values, the constraints' most, from -4 to 4 so that triples
    // count often, drawn once; then 800000 rounds, the r-th setting one
    // value afresh and answering
    let mut seed = 3392;
    let n: i64 = 100;
    let mut nums: Vec<i64> = (0..n).map(|_| next_random(&mut seed) % 9 - 4).collect();
    let mut total: i64 = 0;
    let mut check: i64 = 0;
    for r in 0..800000i64 {
        nums[(r * 7919 % n) as usize] = next_random(&mut seed) % 9 - 4;
        let got = count_subarrays(&nums);
        total += got;
        check = (check * 31 + got) % 1000000007;
    }
    println!("800000 rounds over 100 values: sum {}, checksum {}", total, check);
}
