// LeetCode #3311 -- the bench, in Rust, the same as grid.kara: a corner
// of the fewest neighbours, the first row walked from it to the
// unplaced neighbour of fewest neighbours until a node with as few as
// the corner closes it, and each later row the unplaced neighbours of
// the row above.

fn construct_grid_layout(n: i64, edges: &Vec<Vec<i64>>) -> Vec<Vec<i64>> {
    let n = n as usize;
    let mut near: Vec<Vec<i64>> = vec![Vec::new(); n];
    for e in edges.iter() {
        near[e[0] as usize].push(e[1]);
        near[e[1] as usize].push(e[0]);
    }
    let mut corner = 0usize;
    for x in 0..n {
        if near[x].len() < near[corner].len() {
            corner = x;
        }
    }
    let mut placed = vec![false; n];
    let mut row: Vec<i64> = vec![corner as i64];
    placed[corner] = true;
    let mut x = corner;
    loop {
        let mut next: i64 = -1;
        for &y in near[x].iter() {
            if !placed[y as usize] && (next < 0 || near[y as usize].len() < near[next as usize].len()) {
                next = y;
            }
        }
        x = next as usize;
        row.push(next);
        placed[x] = true;
        if near[x].len() == near[corner].len() {
            break;
        }
    }
    let width = row.len();
    let mut grid: Vec<Vec<i64>> = vec![row];
    for _ in 1..n / width {
        let mut below: Vec<i64> = Vec::new();
        for &x in grid[grid.len() - 1].iter() {
            for &y in near[x as usize].iter() {
                if !placed[y as usize] {
                    placed[y as usize] = true;
                    below.push(y);
                    break;
                }
            }
        }
        grid.push(below);
    }
    grid
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn layout(rows: i64, cols: i64, seed: &mut i64) -> Vec<Vec<i64>> {
    let n = rows * cols;
    let mut label: Vec<i64> = (0..n).collect();
    for i in (1..n).rev() {
        let j = next_random(seed) % (i + 1);
        label.swap(i as usize, j as usize);
    }
    let mut edges: Vec<Vec<i64>> = Vec::new();
    for r in 0..rows {
        for c in 0..cols {
            let x = label[(r * cols + c) as usize];
            if c + 1 < cols {
                edges.push(vec![x, label[(r * cols + c + 1) as usize]]);
            }
            if r + 1 < rows {
                edges.push(vec![x, label[((r + 1) * cols + c) as usize]]);
            }
        }
    }
    for i in (1..edges.len() as i64).rev() {
        let j = next_random(seed) % (i + 1);
        edges.swap(i as usize, j as usize);
    }
    edges
}

fn main() {
    // 18 grids of 50000 nodes, the constraints' most, three of each shape
    // from 1 by 50000 to 200 by 250, labels shuffled and edges in a random
    // order, all drawn before any is answered
    let mut seed = 3311i64;
    let shapes = [(1i64, 50000i64), (2, 25000), (10, 5000), (50, 1000), (100, 500), (200, 250)];
    let mut cases: Vec<(i64, Vec<Vec<i64>>)> = Vec::new();
    for _ in 0..3 {
        for &(rows, cols) in shapes.iter() {
            cases.push((rows * cols, layout(rows, cols, &mut seed)));
        }
    }
    let mut check = 0i64;
    let mut cells = 0i64;
    for (n, edges) in cases.iter() {
        let grid = construct_grid_layout(*n, edges);
        for row in grid.iter() {
            for &x in row.iter() {
                check = (check * 31 + x + 1) % 1000000007;
            }
            cells += row.len() as i64;
        }
    }
    println!("{} grids of 50000 nodes: {} cells, checksum {}", cases.len(), cells, check);
}
