// LeetCode #3242 -- the values are 0 to n * n - 1, each once, so the
// constructor records each value's row and column; a sum reads the
// cell and adds its four side or four corner neighbours that lie in
// the grid. O(n^2) to build, O(1) a query

struct NeighborSum {
    grid: Vec<Vec<i64>>,
    at: Vec<(i64, i64)>,
}

impl NeighborSum {
    fn new(grid: &[Vec<i64>]) -> NeighborSum {
        let n = grid.len();
        let mut at = vec![(0i64, 0i64); n * n];
        for r in 0..n {
            for c in 0..n {
                at[grid[r][c] as usize] = (r as i64, c as i64);
            }
        }
        NeighborSum { grid: grid.to_vec(), at }
    }

    fn around(&self, value: i64, steps: &[(i64, i64)]) -> i64 {
        let n = self.grid.len() as i64;
        let (r, c) = self.at[value as usize];
        let mut sum = 0;
        for &(dr, dc) in steps {
            let (y, x) = (r + dr, c + dc);
            if y >= 0 && y < n && x >= 0 && x < n {
                sum += self.grid[y as usize][x as usize];
            }
        }
        sum
    }

    fn adjacent_sum(&self, value: i64) -> i64 {
        self.around(value, &[(-1, 0), (1, 0), (0, -1), (0, 1)].to_vec())
    }

    fn diagonal_sum(&self, value: i64) -> i64 {
        self.around(value, &[(-1, -1), (-1, 1), (1, -1), (1, 1)].to_vec())
    }
}

fn answers(grid: &[Vec<i64>], ops: &[(i64, i64)]) -> Vec<i64> {
    // each op is (0, value) for adjacentSum, (1, value) for diagonalSum
    let service = NeighborSum::new(grid);
    ops.iter().map(|&(kind, value)| if kind == 0 { service.adjacent_sum(value) } else { service.diagonal_sum(value) }).collect()
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn shuffled_grid(n: i64, seed: &mut i64) -> Vec<Vec<i64>> {
    // 0 to n * n - 1 shuffled into an n by n grid
    let mut values: Vec<i64> = (0..n * n).collect();
    for i in (1..n * n).rev() {
        let j = next_random(seed) % (i + 1);
        values.swap(i as usize, j as usize);
    }
    (0..n).map(|r| (0..n).map(|c| values[(r * n + c) as usize]).collect()).collect()
}

fn random_ops(n: i64, count: i64, seed: &mut i64) -> Vec<(i64, i64)> {
    (0..count)
        .map(|_| {
            let kind = next_random(seed) % 2;
            (kind, next_random(seed) % (n * n))
        })
        .collect()
}

fn main() {
    // 3000 grids of 10 by 10, the constraints' most, each asked 200
    // queries, 2 n^2, the constraints' most; all drawn before any is
    // answered, each answered 8 rounds over
    let mut seed = 3242i64;
    let mut cases: Vec<(Vec<Vec<i64>>, Vec<(i64, i64)>)> = Vec::new();
    for _ in 0..3000 {
        let grid = shuffled_grid(10, &mut seed);
        let ops = random_ops(10, 200, &mut seed);
        cases.push((grid, ops));
    }
    let mut total = 0i64;
    let mut check = 0i64;
    for _ in 0..8 {
        for (grid, ops) in &cases {
            for s in answers(grid, ops) {
                total += s;
                check = (check * 31 + s) % 1000000007;
            }
        }
    }
    println!("3000 grids of 10 by 10, 200 queries each, 8 rounds: sum {}, checksum {}", total, check);
}
