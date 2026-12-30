fn main() {
    let mut seed: i64 = 3649;
    let mut check: i64 = 0;
    for _ in 0..20 {
        let mut mags: Vec<i64> = Vec::with_capacity(20000);
        for _ in 0..20000 {
            seed = (seed * 1103515245 + 12345) % 2147483648;
            mags.push(((seed / 65536) % 2000001 - 1000000).abs());
        }
        mags.sort();
        let mut ans: i64 = 0;
        let mut right: usize = 0;
        for i in 0..mags.len() {
            if right < i + 1 { right = i + 1; }
            while right < mags.len() && mags[right] <= 2 * mags[i] { right += 1; }
            ans += (right - i - 1) as i64;
        }
        check = (check * 131 + ans) % 1000000007;
    }
    println!("20 cases: checksum {}", check);
}
