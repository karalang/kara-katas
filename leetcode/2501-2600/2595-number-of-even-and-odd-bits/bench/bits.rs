// LeetCode #2595: Number of Even and Odd Bits -- the ★ arm in Rust,
// benched: the same bit walk and the same workload as bits.kara.

fn even_odd_bit(n: i64) -> Vec<i64> {
    let mut counts = vec![0, 0];
    let mut rest = n;
    let mut index = 0;
    while rest > 0 {
        counts[index] += rest & 1;
        rest >>= 1;
        index ^= 1;
    }
    counts
}

fn main() {
    let mut check: i64 = 0;
    for sweep in 0..20000i64 {
        for n in 1..1001 {
            let answer = even_odd_bit(n);
            check = (check * 31 + answer[0] * 11 + answer[1] + sweep) % 1000000007;
        }
    }
    println!("20000 sweeps over 1000 n: checksum {}", check);
}
