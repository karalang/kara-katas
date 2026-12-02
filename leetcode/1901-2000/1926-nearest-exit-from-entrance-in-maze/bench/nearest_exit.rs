// LeetCode #1926: Nearest Exit from Entrance in Maze -- bench: the ★ arm
// over 20 mazes of 100 by 100 built once, 4000 calls

use std::collections::VecDeque;

fn nearest_exit(maze: &[Vec<u8>], entrance: &[i64]) -> i64 {
    let rows = maze.len() as i64;
    let cols = maze[0].len() as i64;
    let mut seen = vec![vec![false; cols as usize]; rows as usize];
    let mut queue: VecDeque<(i64, i64, i64)> = VecDeque::new();
    seen[entrance[0] as usize][entrance[1] as usize] = true;
    queue.push_back((entrance[0], entrance[1], 0));
    let steps = [(0, 1), (1, 0), (0, -1), (-1, 0)];
    while let Some((r, c, d)) = queue.pop_front() {
        for &(dr, dc) in steps.iter() {
            let nr = r + dr;
            let nc = c + dc;
            if nr < 0 || nc < 0 || nr >= rows || nc >= cols {
                continue;
            }
            if maze[nr as usize][nc as usize] == b'+' || seen[nr as usize][nc as usize] {
                continue;
            }
            if nr == 0 || nc == 0 || nr == rows - 1 || nc == cols - 1 {
                return d + 1;
            }
            seen[nr as usize][nc as usize] = true;
            queue.push_back((nr, nc, d + 1));
        }
    }
    -1
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn maze_of(seed: &mut i64) -> Vec<Vec<u8>> {
    let mut maze = Vec::new();
    for r in 0..100 {
        let mut row = Vec::new();
        for c in 0..100 {
            let border = r == 0 || c == 0 || r == 99 || c == 99;
            row.push(if border || next_random(seed) % 10 < 3 { b'+' } else { b'.' });
        }
        maze.push(row);
    }
    let gap = (1 + next_random(seed) % 98) as usize;
    maze[99][gap] = b'.';
    maze[98][gap] = b'.';
    maze
}

fn main() {
    let mut seed = 1926;
    let mut mazes = Vec::new();
    for _ in 0..20 {
        mazes.push(maze_of(&mut seed));
    }
    let mut check: i64 = 0;
    for i in 0..4000i64 {
        let maze = &mazes[((check + i) % 20) as usize];
        let r = 1 + (check + 7 * i) % 98;
        let c = 1 + (check / 98 + 13 * i) % 98;
        let got = if maze[r as usize][c as usize] == b'.' { nearest_exit(maze, &[r, c]) } else { 0 };
        check = (check * 31 + got + 1) % 1000000007;
    }
    println!("4000 calls: checksum {}", check);
}
