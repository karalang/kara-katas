// LeetCode #1982 bench: ten arrays of 15 values from -666 to 666, each
// array's 32768 subset sums shuffled, drawn once; then 300 calls of the ★
// arm, each on the sums the checksum so far picks, the values it finds
// folded into the checksum in the order found.

fn recover_array(n: usize, sums: &[i64]) -> Vec<i64> {
    // the two smallest sums differ by the smallest magnitude `d` among the
    // values; the sums split into those without that value and those with
    // it, paired off from the smallest up by two pointers over the sorted
    // list. The value is `d` when the half without it still holds a zero,
    // and `-d` otherwise, and the search goes on in the half that does
    let mut cur = sums.to_vec();
    cur.sort();
    let mut answer: Vec<i64> = Vec::new();
    for _ in 0..n {
        let d = cur[1] - cur[0];
        let mut used = vec![false; cur.len()];
        let mut without: Vec<i64> = Vec::new();
        let mut with: Vec<i64> = Vec::new();
        let mut j = 0;
        for i in 0..cur.len() {
            if used[i] {
                continue;
            }
            used[i] = true;
            if j <= i {
                j = i + 1;
            }
            while used[j] || cur[j] != cur[i] + d {
                j += 1;
            }
            used[j] = true;
            without.push(cur[i]);
            with.push(cur[j]);
        }
        if without.contains(&0) {
            answer.push(d);
            cur = without;
        } else {
            answer.push(-d);
            cur = with;
        }
    }
    answer
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn main() {
    let mut seed = 1982;
    let n = 15;
    let mut sets: Vec<Vec<i64>> = Vec::new();
    for _ in 0..10 {
        let mut sums: Vec<i64> = vec![0];
        for _ in 0..n {
            let v = next_random(&mut seed) % 1333 - 666;
            let more: Vec<i64> = sums.iter().map(|s| s + v).collect();
            sums.extend(more);
        }
        let mut i = sums.len() - 1;
        while i > 0 {
            let j = (next_random(&mut seed) % (i as i64 + 1)) as usize;
            sums.swap(i, j);
            i -= 1;
        }
        sets.push(sums);
    }
    let mut check: i64 = 0;
    for _ in 0..300 {
        let k = (check % 10) as usize;
        for v in recover_array(n, &sets[k]) {
            check = (check * 31 + v + 667) % 1000000007;
        }
    }
    println!("300 calls: checksum {}", check);
}
