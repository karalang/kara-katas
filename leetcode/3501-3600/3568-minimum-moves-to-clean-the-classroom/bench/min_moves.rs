// LeetCode #3568 bench -- Rust: the
// star arm (breadth-first search over
// (cell, collected-litter mask) with
// best-energy dominance, directions
// up, right, down, left) on 100 grids
// of 12x12 generated in the loop from
// the LCG (seed 3568): energy uniform
// in 7..12, the 144 cells shuffled by
// Fisher-Yates draws, the start and
// 10 litter placed on the first
// eleven shuffled cells, and each
// remaining cell an obstacle with
// probability 2/10, a reset with
// probability 1/10, else empty.
// Generation is inside the timed
// region for every implementation.
// The sink folds each answer as check
// = (check * 131 + got + 1) %
// 1000000007, the +1 keeping -1
// answers distinct in the fold.

use std::collections::VecDeque;

const DIRS: [(i64, i64); 4] =
    [(-1, 0), (0, 1), (1, 0), (0, -1)];

fn min_moves(classroom: &[String],
        energy: i64) -> i64 {
    if classroom.is_empty()
            || classroom[0].is_empty() {
        return -1;
    }
    let m = classroom.len() as i64;
    let n = classroom[0].len() as i64;
    let mut kind = vec![0i64; (m * n) as usize];
    let mut litter = vec![-1i64; (m * n) as usize];
    let mut start: i64 = -1;
    let mut nl: i64 = 0;
    for i in 0..m {
        let row: Vec<char> = classroom[i as usize]
            .chars().collect();
        for j in 0..n {
            let cell = i * n + j;
            match row[j as usize] {
                'S' => {
                    kind[cell as usize] = 1;
                    start = cell;
                }
                'L' => {
                    kind[cell as usize] = 2;
                    litter[cell as usize] = nl;
                    nl += 1;
                }
                'R' => kind[cell as usize] = 3,
                'X' => kind[cell as usize] = 4,
                _ => {}
            }
        }
    }
    if nl == 0 {
        return 0;
    }
    if start < 0 {
        return -1;
    }
    let full = (1i64 << nl) - 1;
    let mut best = vec![-1i64;
        ((m * n) << nl) as usize];
    let mut queue: VecDeque<(i64, i64, i64, i64)> =
        VecDeque::new();
    best[(start << nl) as usize] = energy;
    queue.push_back((start, 0, energy, 0));
    while let Some((cell, mask, e, d)) =
            queue.pop_front() {
        if mask == full {
            return d;
        }
        if e == 0 {
            continue;
        }
        let (r, c) = (cell / n, cell % n);
        for (dr, dc) in DIRS {
            let (x, y) = (r + dr, c + dc);
            if x >= 0 && x < m && y >= 0 && y < n {
                let v = x * n + y;
                if kind[v as usize] == 4 {
                    continue;
                }
                let mut nmask = mask;
                if kind[v as usize] == 2 {
                    nmask = mask
                        | (1i64 << litter[v as usize]);
                }
                let ne = if kind[v as usize] == 3 {
                    energy
                } else {
                    e - 1
                };
                let idx = (v << nl) | nmask;
                if best[idx as usize] >= ne {
                    continue;
                }
                best[idx as usize] = ne;
                queue.push_back((v, nmask, ne, d + 1));
            }
        }
    }
    -1
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345)
        % 2147483648;
    *seed / 65536
}

fn main() {
    let mut seed: i64 = 3568;
    let mut check: i64 = 0;
    for _case in 0..100 {
        let energy = 7 + next_random(&mut seed) % 6;
        let mut cells: Vec<i64> =
            (0..144).collect();
        let mut i = 143i64;
        while i > 0 {
            let j = next_random(&mut seed) % (i + 1);
            cells.swap(i as usize, j as usize);
            i -= 1;
        }
        let mut grid = vec![vec!['.'; 12]; 12];
        grid[(cells[0] / 12) as usize]
            [(cells[0] % 12) as usize] = 'S';
        for v in 0..10 {
            let cell = cells[1 + v];
            grid[(cell / 12) as usize]
                [(cell % 12) as usize] = 'L';
        }
        for idx in 11..144 {
            let cell = cells[idx];
            let draw = next_random(&mut seed) % 10;
            if draw < 2 {
                grid[(cell / 12) as usize]
                    [(cell % 12) as usize] = 'X';
            } else if draw == 2 {
                grid[(cell / 12) as usize]
                    [(cell % 12) as usize] = 'R';
            }
        }
        let rows: Vec<String> = grid.iter()
            .map(|r| r.iter().collect())
            .collect();
        let got = min_moves(&rows, energy);
        check = (check * 131 + got + 1)
            % 1000000007;
    }
    println!("100 cases: checksum {}", check);
}
