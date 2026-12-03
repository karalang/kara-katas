// LeetCode #3225 -- each column ends up black down to some height, and a
// white cell scores when a neighbouring column is black at its row, so
// column j scores its cells from its own height down to the taller of
// its neighbours. Read that as the larger of two runs, one paid by the
// left neighbour and one by the right, and keep one of them: a column
// at height h is open while it has not been paid from the left, and
// paid once it has, and only an open column takes the run its right
// neighbour pays. One step per pair of neighbouring heights. O(n^3)

fn maximum_score(grid: &Vec<Vec<i64>>) -> i64 {
    let n = grid.len();
    let mut above: Vec<Vec<i64>> = vec![vec![0; n + 1]; n];
    for j in 0..n {
        for i in 0..n {
            above[j][i + 1] = above[j][i] + grid[i][j];
        }
    }
    let mut open: Vec<i64> = vec![0; n + 1];
    let mut paid: Vec<i64> = vec![0; n + 1];
    for j in 0..n - 1 {
        let mut next_open: Vec<i64> = vec![0; n + 1];
        let mut next_paid: Vec<i64> = vec![0; n + 1];
        for next in 0..=n {
            for h in 0..=n {
                if next > h {
                    let right = above[j][next] - above[j][h];
                    next_open[next] = next_open[next].max(open[h] + right).max(paid[h]);
                } else {
                    let left = above[j + 1][h] - above[j + 1][next];
                    let before = open[h].max(paid[h]);
                    next_paid[next] = next_paid[next].max(before + left);
                    next_open[next] = next_open[next].max(before);
                }
            }
        }
        open = next_open;
        paid = next_paid;
    }
    *open.iter().chain(paid.iter()).max().unwrap()
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn draw(top: i64, seed: &mut i64) -> i64 {
    let a = next_random(seed);
    (a * 32768 + next_random(seed)) % (top + 1)
}

fn main() {
    let mut seed = 3225;
    let mut grids: Vec<Vec<Vec<i64>>> = Vec::new();
    for _ in 0..8 {
        let grid: Vec<Vec<i64>> = (0..100).map(|_| (0..100).map(|_| draw(1000000000, &mut seed)).collect()).collect();
        grids.push(grid);
    }
    let mut total = 0;
    let mut check: i64 = 0;
    for _ in 0..3 {
        for grid in grids.iter() {
            let score = maximum_score(grid);
            total += score;
            check = (check * 31 + score) % 1000000007;
        }
    }
    println!("8 grids of 100 x 100, 3 rounds: score sum {total}, checksum {check}");
}
