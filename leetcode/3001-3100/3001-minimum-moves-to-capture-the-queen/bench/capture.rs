// LeetCode #3001: Minimum Moves to Capture The Queen -- the bench twin
// of capture.kara: 1 when the rook or the bishop reaches the queen now,
// unblocked by the other, else 2.

fn between(a: i64, m: i64, b: i64) -> bool {
    a.min(b) < m && m < a.max(b)
}

fn min_moves_to_capture_the_queen(a: i64, b: i64, c: i64, d: i64, e: i64, f: i64) -> i64 {
    let rook = (a == e && !(c == a && between(b, d, f))) || (b == f && !(d == b && between(a, c, e)));
    let bishop = (c - e).abs() == (d - f).abs()
        && !((a - c).abs() == (b - d).abs() && (a - e).abs() == (b - f).abs() && between(c, a, e) && between(d, b, f));
    if rook || bishop { 1 } else { 2 }
}

fn main() {
    let rounds = 400i64;
    let mut check = 0i64;
    for round in 0..rounds {
        for rook in 0..64i64 {
            for bishop in 0..64i64 {
                for queen in 0..64i64 {
                    if rook == bishop || rook == queen || bishop == queen {
                        continue;
                    }
                    let moves = min_moves_to_capture_the_queen(rook / 8 + 1, rook % 8 + 1, bishop / 8 + 1, bishop % 8 + 1, queen / 8 + 1, queen % 8 + 1);
                    check = (check * 31 + moves + round) % 1000000007;
                }
            }
        }
    }
    println!("249984 placements, {} rounds: checksum {}", rounds, check);
}
