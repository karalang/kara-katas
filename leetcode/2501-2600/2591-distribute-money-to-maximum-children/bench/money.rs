// LeetCode #2591: Distribute Money to Maximum Children -- the ★ arm in
// Rust, benched: the same closed form and the same workload as
// money.kara.

fn dist_money(money: i64, children: i64) -> i64 {
    if money < children {
        return -1;
    }
    let rest = money - children;
    let eights = (rest / 7).min(children);
    let left = rest - 7 * eights;
    if eights == children && left > 0 {
        return eights - 1;
    }
    if eights == children - 1 && left == 3 {
        return eights - 1;
    }
    eights
}

fn main() {
    let mut check: i64 = 0;
    for sweep in 0..10000i64 {
        for money in 1..201 {
            for children in 2..31 {
                check = (check * 31 + dist_money(money, children) + 1 + sweep) % 1000000007;
            }
        }
    }
    println!("10000 sweeps over 5800 cases: checksum {}", check);
}
