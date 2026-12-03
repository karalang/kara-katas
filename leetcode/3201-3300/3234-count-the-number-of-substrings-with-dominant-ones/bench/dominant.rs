// LeetCode #3234 -- a substring with z zeros needs at least z * z ones,
// so z * z + z <= n and no start has to look past about sqrt(n) zeros.
// From each start, the ends with exactly z zeros form one stretch
// between two zeros, and those long enough, z * z + z or more, all
// count. O(n sqrt(n))

fn number_of_substrings(s: &[u8]) -> i64 {
    let n = s.len() as i64;
    let zeros: Vec<i64> = (0..n).filter(|&i| s[i as usize] == b'0').collect();
    let m = zeros.len() as i64;
    let mut total = 0i64;
    let mut k = 0i64;
    for i in 0..n {
        // zeros[k] is the first zero at or after i
        while k < m && zeros[k as usize] < i {
            k += 1;
        }
        let mut z = 0i64;
        while z * z + z <= n {
            // ends with exactly z zeros run from lo to hi
            let lo = if z == 0 { i } else { zeros[(k + z - 1) as usize] };
            let hi = if k + z < m { zeros[(k + z) as usize] - 1 } else { n - 1 };
            let need = i + z * z + z - 1;
            if hi >= lo.max(need) {
                total += hi - lo.max(need) + 1;
            }
            if k + z >= m {
                break;
            }
            z += 1;
        }
    }
    total
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn digits(count: i64, zero_in: i64, seed: &mut i64) -> Vec<u8> {
    // each digit a 0 one time in zero_in, else a 1
    (0..count).map(|_| if next_random(seed) % zero_in == 0 { b'0' } else { b'1' }).collect()
}

fn main() {
    // 3 strings of 40000 digits, the constraints' most, a 0 one time in
    // 2 to 50; all drawn before any is answered
    let mut seed = 3234i64;
    let mut strings: Vec<Vec<u8>> = Vec::new();
    for _ in 0..3 {
        let zero_in = 2 + next_random(&mut seed) % 49;
        strings.push(digits(40000, zero_in, &mut seed));
    }
    let mut total = 0i64;
    let mut check = 0i64;
    for s in &strings {
        let count = number_of_substrings(s);
        total += count;
        check = (check * 31 + count % 1000003) % 1000000007;
    }
    println!("3 strings of 40000 digits: substring sum {}, checksum {}", total, check);
}
