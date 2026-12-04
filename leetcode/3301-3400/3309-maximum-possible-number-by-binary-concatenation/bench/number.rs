// LeetCode #3309 -- the bench, in Rust, the same as number.kara: each of
// the six orders of the three numbers joined by shifting left by the
// next one's bit length and or-ing it in, and the largest kept.

fn bit_length(x: i64) -> i64 {
    64 - x.leading_zeros() as i64
}

fn join(a: i64, b: i64) -> i64 {
    (a << bit_length(b)) | b
}

fn max_good_number(nums: &[i64]) -> i64 {
    let mut best = 0;
    for i in 0..3 {
        for j in 0..3 {
            for k in 0..3 {
                if i != j && j != k && i != k {
                    best = best.max(join(join(nums[i], nums[j]), nums[k]));
                }
            }
        }
    }
    best
}

fn main() {
    // every triple of values from 1 to 115, in order
    let mut total = 0i64;
    let mut check = 0i64;
    for a in 1..116 {
        for b in 1..116 {
            for c in 1..116 {
                let best = max_good_number(&vec![a, b, c]);
                total += best;
                check = (check * 31 + best) % 1000000007;
            }
        }
    }
    println!("every triple up to 115: sum {}, checksum {}", total, check);
}
