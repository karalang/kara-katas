// LeetCode #2570: Merge Two 2D Arrays by Summing Values -- the ★ arm's
// two-pointer merge, benched; mirrors merge.kara.

fn merge_arrays(nums1: &[Vec<i64>], nums2: &[Vec<i64>]) -> Vec<Vec<i64>> {
    let mut merged: Vec<Vec<i64>> = Vec::new();
    let (mut i, mut j) = (0, 0);
    while i < nums1.len() || j < nums2.len() {
        if j == nums2.len() || (i < nums1.len() && nums1[i][0] < nums2[j][0]) {
            merged.push(nums1[i].clone());
            i += 1;
        } else if i == nums1.len() || nums2[j][0] < nums1[i][0] {
            merged.push(nums2[j].clone());
            j += 1;
        } else {
            merged.push(vec![nums1[i][0], nums1[i][1] + nums2[j][1]]);
            i += 1;
            j += 1;
        }
    }
    merged
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn main() {
    let mut seed = 2570;
    let mut lists: Vec<Vec<Vec<i64>>> = Vec::new();
    for _ in 0..1000 {
        let mut pairs: Vec<Vec<i64>> = Vec::new();
        for id in 1..1001 {
            if next_random(&mut seed) % 2 == 0 {
                pairs.push(vec![id, next_random(&mut seed) % 1000 + 1]);
            }
        }
        lists.push(pairs);
    }
    let count = lists.len();
    let mut check: i64 = 0;
    for pass in 0..10i64 {
        for a in 0..count {
            let at = (next_random(&mut seed) % lists[a].len() as i64) as usize;
            lists[a][at][1] += pass;
        }
        let start = (check % count as i64) as usize;
        for i in 0..count {
            let a = (start + i) % count;
            let b = (a + 1) % count;
            for pair in merge_arrays(&lists[a], &lists[b]) {
                check = (check * 31 + pair[0] * 1001 + pair[1] + pass) % 1000000007;
            }
        }
    }
    println!("10 passes over 1000 lists of ids to 1000: checksum {}", check);
}
