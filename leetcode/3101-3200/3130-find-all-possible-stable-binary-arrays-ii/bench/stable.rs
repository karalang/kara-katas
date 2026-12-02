// LeetCode #3130 bench -- the ★ arm: ends[i][j][b] counts the stable
// arrays of i zeros and j ones ending in bit b; a bit put after any
// array is stable unless it makes a run of limit + 1, and those arrays
// are taken away.

fn number_of_stable_arrays(zero: usize, one: usize, limit: usize) -> i64 {
    let m = 1000000007i64;
    let mut ends = vec![vec![[0i64; 2]; one + 1]; zero + 1];
    for i in 1..=zero.min(limit) {
        ends[i][0][0] = 1;
    }
    for j in 1..=one.min(limit) {
        ends[0][j][1] = 1;
    }
    for i in 1..=zero {
        for j in 1..=one {
            let mut zero_end = ends[i - 1][j][0] + ends[i - 1][j][1];
            if i > limit {
                zero_end -= ends[i - limit - 1][j][1];
            }
            let mut one_end = ends[i][j - 1][0] + ends[i][j - 1][1];
            if j > limit {
                one_end -= ends[i][j - limit - 1][0];
            }
            ends[i][j][0] = ((zero_end % m) + m) % m;
            ends[i][j][1] = ((one_end % m) + m) % m;
        }
    }
    (ends[zero][one][0] + ends[zero][one][1]) % m
}

fn main() {
    let mut check = 0i64;
    for k in 0..8 {
        let limit = 1 + 125 * k;
        check = (check * 31 + number_of_stable_arrays(1000, 1000, limit)) % 1000000007;
    }
    println!("1000 zeros and 1000 ones at 8 limits: checksum {check}");
}
