// Mirror of child.kara's bench (the ★ arm).

fn number_of_child(n: i64, k: i64) -> i64 {
    let r = k % (2 * (n - 1));
    if r < n { r } else { 2 * (n - 1) - r }
}

fn main() {
    let mut total: i64 = 0;
    let mut check: i64 = 0;
    for r in 0..9000i64 {
        for n in 2..=50i64 {
            for j in 0..50i64 {
                let child = number_of_child(n, 1 + (j + r) % 50);
                total += child;
                check = (check * 31 + child + 1) % 1000000007;
            }
        }
    }
    println!("2450 pairs, 9000 rounds: index sum {}, checksum {}", total, check);
}
