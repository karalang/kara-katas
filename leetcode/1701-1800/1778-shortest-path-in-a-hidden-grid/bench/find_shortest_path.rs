// LeetCode #1778 bench -- Rust: the star arm (iterative DFS
// exploration through GridMaster, BFS over the discovered
// HashMap) on 20 rounds of a 200x200 random grid (25% blocked,
// LCG), start (0, 0), target (199, 199).

use std::collections::HashMap;

struct GridMaster {
    grid: Vec<Vec<i64>>,
    r: i64,
    c: i64,
}

impl GridMaster {
    fn can_move(&mut self, dir: char) -> bool {
        let (mut nr, mut nc) = (self.r, self.c);
        match dir {
            'U' => nr -= 1,
            'D' => nr += 1,
            'L' => nc -= 1,
            'R' => nc += 1,
            _ => {}
        }
        nr >= 0
            && nr < self.grid.len() as i64
            && nc >= 0
            && nc < self.grid[nr as usize].len() as i64
            && self.grid[nr as usize][nc as usize] != 0
    }
    fn move_dir(&mut self, dir: char) -> bool {
        if !self.can_move(dir) {
            return false;
        }
        match dir {
            'U' => self.r -= 1,
            'D' => self.r += 1,
            'L' => self.c -= 1,
            'R' => self.c += 1,
            _ => {}
        }
        true
    }
    fn is_target(&mut self) -> bool {
        self.grid[self.r as usize][self.c as usize] == 2
    }
}

fn find_shortest_path(grid: Vec<Vec<i64>>) -> i64 {
    let (mut sr, mut sc) = (0i64, 0i64);
    for (r, row) in grid.iter().enumerate() {
        for (c, &cell) in row.iter().enumerate() {
            if cell == -1 {
                sr = r as i64;
                sc = c as i64;
            }
        }
    }
    let mut master = GridMaster { grid, r: sr, c: sc };
    let dirs = ['U', 'D', 'L', 'R'];
    let dr = [-1i64, 1, 0, 0];
    let dc = [0i64, 0, -1, 1];
    let mut discovered: HashMap<(i64, i64), i64> = HashMap::new();
    discovered.insert((0, 0), 1);
    let mut target: Option<(i64, i64)> = None;
    let mut stack: Vec<(i64, i64, usize)> = vec![(0, 0, 0)];
    let (mut cr, mut cc) = (0i64, 0i64);
    while let Some(&(r, c, k)) = stack.last() {
        if k < 4 {
            let top = stack.len() - 1;
            stack[top].2 += 1;
            let (nr, nc) = (r + dr[k], c + dc[k]);
            if !discovered.contains_key(&(nr, nc)) && master.can_move(dirs[k]) {
                master.move_dir(dirs[k]);
                cr = nr;
                cc = nc;
                let cell = if master.is_target() { 2 } else { 1 };
                discovered.insert((nr, nc), cell);
                if cell == 2 {
                    target = Some((nr, nc));
                }
                stack.push((nr, nc, 0));
            }
        } else {
            stack.pop();
            if let Some(&(pr, pc, _)) = stack.last() {
                for k in 0..4 {
                    if cr + dr[k] == pr && cc + dc[k] == pc {
                        master.move_dir(dirs[k]);
                    }
                }
                cr = pr;
                cc = pc;
            }
        }
    }
    let target = match target {
        Some(t) => t,
        None => return -1,
    };
    let mut dist: HashMap<(i64, i64), i64> = HashMap::new();
    dist.insert((0, 0), 0);
    let mut queue: Vec<(i64, i64)> = vec![(0, 0)];
    let mut head = 0usize;
    while head < queue.len() {
        let cur = queue[head];
        head += 1;
        let d = dist[&cur];
        for k in 0..4 {
            let nxt = (cur.0 + dr[k], cur.1 + dc[k]);
            if discovered.contains_key(&nxt) && !dist.contains_key(&nxt) {
                if nxt == target {
                    return d + 1;
                }
                dist.insert(nxt, d + 1);
                queue.push(nxt);
            }
        }
    }
    -1
}

fn main() {
    let mut seed: i64 = 1778;
    let mut check: i64 = 0;
    for _ in 0..20 {
        let mut grid: Vec<Vec<i64>> = Vec::new();
        for _ in 0..200 {
            let mut row: Vec<i64> = Vec::new();
            for _ in 0..200 {
                seed = (seed * 1103515245 + 12345) % 2147483648;
                row.push(if (seed / 65536) % 100 < 25 { 0 } else { 1 });
            }
            grid.push(row);
        }
        grid[0][0] = -1;
        grid[199][199] = 2;
        let ans = find_shortest_path(grid);
        check = (check * 131 + ans + 2) % 1000000007;
    }
    println!("20 rounds of 200x200 random grid: checksum {}", check);
}
