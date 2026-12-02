// LeetCode #1964 bench: ten lists of 10^5 random heights of 1 to 10^7
// drawn once; then 50 calls of the ★ arm, each on the list the checksum so
// far picks, the answer folded into the checksum.

fn longest_obstacle_course_at_each_position(obstacles: &[i64]) -> Vec<i64> {
    // `tails[k]` is the smallest last height of a course of `k + 1`
    // obstacles so far; each obstacle goes after the courses whose last
    // height is at most its own, found by a binary search for the first
    // tail above it, which it replaces or which it adds
    let mut tails: Vec<i64> = Vec::new();
    let mut answer: Vec<i64> = Vec::new();
    for &x in obstacles {
        let mut lo = 0usize;
        let mut hi = tails.len();
        while lo < hi {
            let mid = (lo + hi) / 2;
            if tails[mid] <= x {
                lo = mid + 1;
            } else {
                hi = mid;
            }
        }
        if lo == tails.len() {
            tails.push(x);
        } else {
            tails[lo] = x;
        }
        answer.push(lo as i64 + 1);
    }
    answer
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn main() {
    let mut seed = 1964;
    let mut lists: Vec<Vec<i64>> = Vec::new();
    for _ in 0..10 {
        let mut o: Vec<i64> = Vec::new();
        for _ in 0..100000 {
            let hi = next_random(&mut seed);
            o.push(1 + (hi * 32768 + next_random(&mut seed)) % 10000000);
        }
        lists.push(o);
    }
    let mut check: i64 = 0;
    for _ in 0..50 {
        let a = longest_obstacle_course_at_each_position(&lists[(check % 10) as usize]);
        for &x in a.iter() {
            check = (check * 31 + x) % 1000000007;
        }
    }
    println!("50 calls: checksum {}", check);
}
