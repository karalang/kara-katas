// LeetCode #2576: Find the Maximum Number of Marked Indices -- the ★ arm's
// two pointers over the sorted halves, benched; mirrors marked.kara.

fn max_marked(nums: &[i64]) -> i64 {
    let mut sorted = nums.to_vec();
    sorted.sort();
    let n = sorted.len();
    let mut j = n - n / 2;
    let mut pairs = 0;
    for i in 0..n / 2 {
        while j < n && 2 * sorted[i] > sorted[j] {
            j += 1;
        }
        if j == n {
            break;
        }
        pairs += 1;
        j += 1;
    }
    2 * pairs
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn draw(seed: &mut i64) -> i64 {
    let hi = next_random(seed);
    (hi * 32768 + next_random(seed)) % 1000000000 + 1
}

fn main() {
    let mut seed = 2576;
    let mut arrays: Vec<Vec<i64>> = Vec::new();
    for _ in 0..100 {
        arrays.push((0..2000).map(|_| draw(&mut seed)).collect());
    }
    let count = arrays.len();
    let mut check: i64 = 0;
    for pass in 0..100i64 {
        for a in 0..count {
            let at = (next_random(&mut seed) % 2000) as usize;
            arrays[a][at] = draw(&mut seed);
        }
        let start = (check % count as i64) as usize;
        for i in 0..count {
            check = (check * 31 + max_marked(&arrays[(start + i) % count]) + pass) % 1000000007;
        }
    }
    println!("100 passes over 100 arrays of 2000 numbers: checksum {}", check);
}
