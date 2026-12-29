// Bench for LeetCode #3643: the star arm on
// 1000 queries, each a 50x50 grid at the
// constraint ceiling (m = n = 50, the largest
// the constraints allow), generated in the
// loop from the LCG seeded 3643 -- state =
// (state * 1103515245 + 12345) % 2147483648,
// draw = state / 65536 -- continuing across
// queries. Each query draws 2500 values
// uniform in 1..100, inside the constraint
// range, then flips the whole grid as the
// square at x = y = 0 with k = 50, the largest
// square that fits, so the two row pointers
// swap 25 row pairs of 50 cells on every
// query. Generation is inside the timed region
// for every implementation. The sink folds
// every output cell in row-major order as
// check = (check * 131 + ans) % 1000000007
// and prints "1000 cases: checksum N".
//

fn reverse_submatrix(grid: &[Vec<i64>],
    x: i64, y: i64, k: i64) -> Vec<Vec<i64>>
{
    let mut out: Vec<Vec<i64>> = grid.to_vec();
    let mut top = x;
    let mut bottom = x + k - 1;
    while top < bottom {
        for j in y..y + k {
            let tmp = out[top as usize]
                [j as usize];
            out[top as usize][j as usize] =
                out[bottom as usize][j as usize];
            out[bottom as usize][j as usize] =
                tmp;
        }
        top += 1;
        bottom -= 1;
    }
    out
}

fn next_random(state: &mut i64) -> i64 {
    *state = (*state * 1103515245 + 12345)
        % 2147483648;
    *state / 65536
}

fn main() {
    let mut state: i64 = 3643;
    let mut check: i64 = 0;
    for _q in 0..1000 {
        let mut grid: Vec<Vec<i64>> =
            Vec::with_capacity(50);
        for _i in 0..50 {
            let mut row: Vec<i64> =
                Vec::with_capacity(50);
            for _j in 0..50 {
                row.push(
                    1 + next_random(&mut state)
                        % 100);
            }
            grid.push(row);
        }
        let out = reverse_submatrix(
            &grid, 0, 0, 50);
        for i in 0..50 {
            for j in 0..50 {
                check = (check * 131
                    + out[i][j]) % 1000000007;
            }
        }
    }
    println!("1000 cases: checksum {}", check);
}
