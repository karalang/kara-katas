// LeetCode #1970 bench: ten orders of the 2 * 10^4 cells of a grid of 100
// rows by 200 columns drawn once; then 500 calls of the ★ arm, each on the
// order the checksum so far picks.

// the root of `x`'s set, every node on the way pointed at it
fn find(parent: &mut Vec<i64>, x: i64) -> i64 {
    let mut root = x;
    while parent[root as usize] != root {
        root = parent[root as usize];
    }
    let mut y = x;
    while parent[y as usize] != root {
        let next = parent[y as usize];
        parent[y as usize] = root;
        y = next;
    }
    root
}

fn latest_day_to_cross(row: i64, col: i64, cells: &[Vec<i64>]) -> i64 {
    // the days run backwards, each cell turned back to land and joined to
    // its land neighbours in a union-find, with two more nodes for the top
    // and the bottom row; the first day, counted back, on which they meet
    // is the last one a walk can cross
    let n = row * col;
    let top = n;
    let bottom = n + 1;
    let mut parent: Vec<i64> = (0..n + 2).collect();
    let mut land: Vec<bool> = vec![false; n as usize];
    let steps = [(0i64, 1i64), (0, -1), (1, 0), (-1, 0)];
    for day in (0..n).rev() {
        let r = cells[day as usize][0] - 1;
        let c = cells[day as usize][1] - 1;
        let at = r * col + c;
        land[at as usize] = true;
        if r == 0 {
            let a = find(&mut parent, at);
            parent[a as usize] = find(&mut parent, top);
        }
        if r == row - 1 {
            let a = find(&mut parent, at);
            parent[a as usize] = find(&mut parent, bottom);
        }
        for &(dr, dc) in steps.iter() {
            let nr = r + dr;
            let nc = c + dc;
            if nr >= 0 && nr < row && nc >= 0 && nc < col && land[(nr * col + nc) as usize] {
                let a = find(&mut parent, at);
                parent[a as usize] = find(&mut parent, nr * col + nc);
            }
        }
        if find(&mut parent, top) == find(&mut parent, bottom) {
            return day;
        }
    }
    0
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn main() {
    let mut seed = 1970;
    let mut orders: Vec<Vec<Vec<i64>>> = Vec::new();
    for _ in 0..10 {
        let mut cells: Vec<Vec<i64>> = Vec::new();
        for r in 1..101 {
            for c in 1..201 {
                cells.push(vec![r, c]);
            }
        }
        for i in (1..cells.len() as i64).rev() {
            let j = next_random(&mut seed) % (i + 1);
            cells.swap(i as usize, j as usize);
        }
        orders.push(cells);
    }
    let mut check: i64 = 0;
    for _ in 0..500 {
        let day = latest_day_to_cross(100, 200, &orders[(check % 10) as usize]);
        check = (check * 31 + day) % 1000000007;
    }
    println!("500 calls: checksum {}", check);
}
