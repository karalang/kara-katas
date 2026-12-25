// LeetCode #3552 bench -- Rust: the
// star arm (0-1 BFS with a deque,
// per-letter portal lists, each
// letter teleporting at most once)
// on 200 grids of 120x120 generated
// in the loop from the LCG (seed
// 3552). Each cell draws once: 15
// draws in 100 are walls, 2 are
// portals with the letter taken
// from the draw over 'A'..'Z', the
// rest are open; the start and goal
// cells are forced open after their
// draws. Generation is inside the
// timed region. The checksum folds
// in every answer as check = (check
// * 131 + got + 2) % 1000000007.

use std::collections::VecDeque;

fn min_moves(matrix: &Vec<String>) -> i64 {
    if matrix.is_empty() {
        return -1;
    }
    let cells: Vec<Vec<char>> = matrix
        .iter()
        .map(|row| row.chars().collect())
        .collect();
    let m = cells.len() as i64;
    let n = cells[0].len() as i64;
    if n == 0 {
        return -1;
    }
    let mut portals: Vec<Vec<i64>> =
        vec![Vec::new(); 26];
    for i in 0..m {
        for j in 0..n {
            let ch = cells[i as usize][j as usize];
            if ('A'..='Z').contains(&ch) {
                portals[ch as usize - 65]
                    .push(i * n + j);
            }
        }
    }
    let mut dist: Vec<i64> =
        vec![-1; (m * n) as usize];
    dist[0] = 0;
    let mut used: Vec<bool> = vec![false; 26];
    let mut deque: VecDeque<i64> = VecDeque::new();
    deque.push_back(0);
    let dr: [i64; 4] = [-1, 1, 0, 0];
    let dc: [i64; 4] = [0, 0, -1, 1];
    while let Some(u) = deque.pop_front() {
        let d = dist[u as usize];
        if u == m * n - 1 {
            return d;
        }
        let i = u / n;
        let j = u % n;
        let ch = cells[i as usize][j as usize];
        if ('A'..='Z').contains(&ch)
                && !used[ch as usize - 65] {
            used[ch as usize - 65] = true;
            for v in &portals[ch as usize - 65] {
                if dist[*v as usize] < 0
                        || dist[*v as usize] > d {
                    dist[*v as usize] = d;
                    deque.push_front(*v);
                }
            }
        }
        for t in 0..4 {
            let x = i + dr[t];
            let y = j + dc[t];
            if x >= 0 && x < m && y >= 0 && y < n
                    && cells[x as usize]
                        [y as usize] != '#' {
                let v = x * n + y;
                if dist[v as usize] < 0
                        || dist[v as usize] > d + 1 {
                    dist[v as usize] = d + 1;
                    deque.push_back(v);
                }
            }
        }
    }
    dist[(m * n - 1) as usize]
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345)
        % 2147483648;
    *seed / 65536
}

fn main() {
    let size: i64 = 120;
    let letters: Vec<char> =
        "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
            .chars().collect();
    let mut seed: i64 = 3552;
    let mut check: i64 = 0;
    for _case in 0..200 {
        let mut grid: Vec<String> = Vec::new();
        for i in 0..size {
            let mut row = String::new();
            for j in 0..size {
                let r = next_random(&mut seed);
                let mut ch = '.';
                if r % 100 < 15 {
                    ch = '#';
                } else if r % 100 < 17 {
                    ch = letters
                        [((r / 100) % 26) as usize];
                }
                if (i == 0 && j == 0)
                        || (i == size - 1
                            && j == size - 1) {
                    ch = '.';
                }
                row.push(ch);
            }
            grid.push(row);
        }
        let got = min_moves(&grid);
        check = (check * 131 + got + 2)
            % 1000000007;
    }
    println!("200 cases: checksum {}", check);
}
