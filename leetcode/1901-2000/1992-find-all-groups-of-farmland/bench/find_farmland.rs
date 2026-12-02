// LeetCode #1992 bench: ten 300 by 300 grids of up to 3000 random
// rectangles of land, sides up to 20, drawn once; then 600 calls of the ★
// arm, each on the grid the checksum so far picks, the groups folded into
// the checksum in the order found.

fn find_farmland(land: &[Vec<i64>]) -> Vec<Vec<i64>> {
    // the grid scanned row by row; the first cell of a group met is its
    // top left corner, as the groups are rectangles, and the group runs
    // down and right from it while the land does. Its cells are marked
    // seen, so no other cell of it starts a group
    let m = land.len();
    let n = land[0].len();
    let mut seen = vec![vec![false; n]; m];
    let mut groups: Vec<Vec<i64>> = Vec::new();
    for r in 0..m {
        for c in 0..n {
            if land[r][c] == 0 || seen[r][c] {
                continue;
            }
            let mut bottom = r;
            while bottom + 1 < m && land[bottom + 1][c] == 1 {
                bottom += 1;
            }
            let mut right = c;
            while right + 1 < n && land[r][right + 1] == 1 {
                right += 1;
            }
            for row in seen.iter_mut().take(bottom + 1).skip(r) {
                for cell in row.iter_mut().take(right + 1).skip(c) {
                    *cell = true;
                }
            }
            groups.push(vec![r as i64, c as i64, bottom as i64, right as i64]);
        }
    }
    groups
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

// a 300 by 300 grid with up to 3000 random rectangles of land placed where
// each would touch no other, sides up to 20
fn random_land(seed: &mut i64) -> Vec<Vec<i64>> {
    let (m, n) = (300i64, 300i64);
    let mut land = vec![vec![0i64; n as usize]; m as usize];
    for _ in 0..3000 {
        let r = next_random(seed) % m;
        let c = next_random(seed) % n;
        let h = 1 + next_random(seed) % 20;
        let w = 1 + next_random(seed) % 20;
        let (r2, c2) = ((r + h - 1).min(m - 1), (c + w - 1).min(n - 1));
        let mut clear = true;
        for i in (r - 1).max(0)..(r2 + 2).min(m) {
            for j in (c - 1).max(0)..(c2 + 2).min(n) {
                if land[i as usize][j as usize] == 1 {
                    clear = false;
                }
            }
        }
        if clear {
            for i in r..r2 + 1 {
                for j in c..c2 + 1 {
                    land[i as usize][j as usize] = 1;
                }
            }
        }
    }
    land
}

fn main() {
    let mut seed = 1992;
    let grids: Vec<Vec<Vec<i64>>> = (0..10).map(|_| random_land(&mut seed)).collect();
    let mut check: i64 = 0;
    for _ in 0..600 {
        for g in find_farmland(&grids[(check % 10) as usize]) {
            for v in g {
                check = (check * 31 + v + 1) % 1000000007;
            }
        }
    }
    println!("600 calls: checksum {}", check);
}
