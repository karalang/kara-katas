// LeetCode #3030: Find the Grid of Region Average -- the bench twin of
// region.kara: every 3 by 3 window tried, its average added to each cell
// of a region, and a cell with any region given its sum over its count.
fn result_grid(image: &[Vec<i64>], threshold: i64) -> Vec<Vec<i64>> {
    let (m, n) = (image.len(), image[0].len());
    let mut sum = vec![vec![0i64; n]; m];
    let mut count = vec![vec![0i64; n]; m];
    for i in 0..m - 2 {
        for j in 0..n - 2 {
            let mut region = true;
            let mut total = 0;
            for r in i..i + 3 {
                for c in j..j + 3 {
                    total += image[r][c];
                    if c + 1 < j + 3 && (image[r][c] - image[r][c + 1]).abs() > threshold {
                        region = false;
                    }
                    if r + 1 < i + 3 && (image[r][c] - image[r + 1][c]).abs() > threshold {
                        region = false;
                    }
                }
            }
            if region {
                for r in i..i + 3 {
                    for c in j..j + 3 {
                        sum[r][c] += total / 9;
                        count[r][c] += 1;
                    }
                }
            }
        }
    }
    let mut result = image.to_vec();
    for r in 0..m {
        for c in 0..n {
            if count[r][c] > 0 {
                result[r][c] = sum[r][c] / count[r][c];
            }
        }
    }
    result
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn main() {
    let (count, side, rounds) = (10, 500i64, 3i64);
    let mut seed = 3030;
    let mut cases: Vec<Vec<Vec<i64>>> = Vec::new();
    for _ in 0..count {
        cases.push((0..side).map(|i| (0..side).map(|j| (i * 2 + j * 3 + next_random(&mut seed) % 8) % 256).collect()).collect());
    }
    let mut check: i64 = 0;
    for round in 0..rounds {
        for image in cases.iter() {
            let result = result_grid(image, 10);
            for row in result.iter() {
                for &v in row.iter() {
                    check = (check * 31 + v + round) % 1000000007;
                }
            }
        }
    }
    println!("{} images of {} by {}, {} rounds: checksum {}", count, side, side, rounds, check);
}
