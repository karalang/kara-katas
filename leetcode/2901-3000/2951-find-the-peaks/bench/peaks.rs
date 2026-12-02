// LeetCode #2951: Find the Peaks -- Rust mirror of peaks.kara (★): every
// inner index checked against its two neighbours.

fn find_peaks(mountain: &[i64]) -> Vec<i64> {
    let mut peaks = Vec::new();
    for i in 1..mountain.len() - 1 {
        if mountain[i] > mountain[i - 1] && mountain[i] > mountain[i + 1] {
            peaks.push(i as i64);
        }
    }
    peaks
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn main() {
    let count = 100000;
    let rounds = 5;
    let mut seed = 2951;
    let cases: Vec<Vec<i64>> = (0..count).map(|_| (0..100).map(|_| 1 + next_random(&mut seed) % 100).collect()).collect();
    let mut check: i64 = 0;
    for round in 0..rounds {
        for mountain in cases.iter() {
            let peaks = find_peaks(mountain);
            check = (check * 31 + peaks.len() as i64 + round) % 1000000007;
            if let Some(last) = peaks.last() {
                check = (check * 31 + last) % 1000000007;
            }
        }
    }
    println!("{count} ranges of 100 heights, {rounds} rounds: checksum {check}");
}
