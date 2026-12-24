// LeetCode #1868 bench -- Rust: the star arm (two pointers over both
// encodings) on 100 rounds of 20000 pairs of frequency 5 against
// 25000 pairs of frequency 4, values 1 to 100 from the LCG.
fn rle_product(enc1: &[(i64, i64)], enc2: &[(i64, i64)]) -> Vec<(i64, i64)> {
    let mut out: Vec<(i64, i64)> = Vec::new();
    let (mut i, mut j) = (0usize, 0usize);
    let (mut rem1, mut rem2) = (enc1[0].1, enc2[0].1);
    while i < enc1.len() && j < enc2.len() {
        let take = rem1.min(rem2);
        let prod = enc1[i].0 * enc2[j].0;
        if let Some(last) = out.last_mut() {
            if last.0 == prod {
                last.1 += take;
            } else {
                out.push((prod, take));
            }
        } else {
            out.push((prod, take));
        }
        rem1 -= take;
        rem2 -= take;
        if rem1 == 0 {
            i += 1;
            if i < enc1.len() { rem1 = enc1[i].1; }
        }
        if rem2 == 0 {
            j += 1;
            if j < enc2.len() { rem2 = enc2[j].1; }
        }
    }
    out
}

fn main() {
    let mut seed: i64 = 1868;
    let mut check: i64 = 0;
    let mut next = move || {
        seed = (seed * 1103515245 + 12345) % 2147483648;
        seed / 65536
    };
    for _ in 0..100 {
        let enc1: Vec<(i64, i64)> = (0..20000).map(|_| (1 + next() % 100, 5)).collect();
        let enc2: Vec<(i64, i64)> = (0..25000).map(|_| (1 + next() % 100, 4)).collect();
        let got = rle_product(&enc1, &enc2);
        check = (check * 131 + got.len() as i64) % 1000000007;
        for p in &got {
            check = (check * 131 + p.0) % 1000000007;
            check = (check * 131 + p.1) % 1000000007;
        }
    }
    println!("100 rounds of 20000x25000 pairs: checksum {}", check);
}
