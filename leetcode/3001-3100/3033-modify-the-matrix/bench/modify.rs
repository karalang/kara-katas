// LeetCode #3033: Modify the Matrix -- the bench twin of modify.kara:
// each column's largest value found in one pass over the rows, then a
// copy of the matrix with every -1 replaced by its column's largest.
fn modified_matrix(matrix: &Vec<Vec<i64>>) -> Vec<Vec<i64>> {
    let n = matrix[0].len();
    let mut largest = vec![-1i64; n];
    for row in matrix.iter() {
        for j in 0..n {
            largest[j] = largest[j].max(row[j]);
        }
    }
    let mut answer = matrix.clone();
    for row in answer.iter_mut() {
        for j in 0..n {
            if row[j] == -1 {
                row[j] = largest[j];
            }
        }
    }
    answer
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn main() {
    let (count, size, rounds) = (2000, 50, 10i64);
    let mut seed = 3033;
    let mut cases: Vec<Vec<Vec<i64>>> = Vec::new();
    for _ in 0..count {
        let mut matrix: Vec<Vec<i64>> = Vec::new();
        for _ in 0..size {
            let mut row: Vec<i64> = Vec::new();
            for _ in 0..size {
                let r = next_random(&mut seed) % 404;
                row.push(if r < 101 { -1 } else { r % 101 });
            }
            matrix.push(row);
        }
        cases.push(matrix);
    }
    let mut check: i64 = 0;
    for round in 0..rounds {
        for matrix in cases.iter() {
            let answer = modified_matrix(matrix);
            let mut total = 0i64;
            for row in answer.iter() {
                for x in row.iter() {
                    total += x;
                }
            }
            check = (check * 31 + total + round) % 1000000007;
        }
    }
    println!("{} matrices of {} by {}, {} rounds: checksum {}", count, size, size, rounds, check);
}
