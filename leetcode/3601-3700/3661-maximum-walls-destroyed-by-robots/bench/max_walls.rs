// Bench for LeetCode #3661: the star arm
// on 48 cases generated in the loop. Each
// case has 10000 robots and 10000 walls.
// Positions are a modular permutation of
// 1..999983 (999983 is prime): robot i
// stands at 1 + (i * 104729 +
// robot_offset) % 999983 and wall j at 1
// + (j * 99991 + wall_offset) % 999983,
// the offsets drawn from the LCG seeded
// 3661 -- state = (state * 1103515245 +
// 12345) % 2147483648, draw = state /
// 65536 -- continuing across cases, so
// both arrays arrive unsorted and the
// sorts are real work. Each distance is 1
// + draw % 250, drawn between the two
// offsets; sorted neighbours stand about
// 100 apart, so a bullet reaches across
// roughly two gaps and the direction
// choices genuinely trade off. Answers
// run from 8957 to 9117 of the 10000
// walls. The work is the two sorts, then
// the forward program's binary-search
// interval counts, on top of the same
// generation loop every implementation
// runs. Generation is inside the timed
// region for every implementation. The
// sink folds every answer as check =
// (check * 131 + ans) % 1000000007 and
// prints "48 cases: checksum N".

fn count_in_range(walls: &[i64], lo: i64,
        hi: i64) -> i64 {
    if lo > hi {
        return 0;
    }
    (walls.partition_point(|w| *w <= hi)
        - walls.partition_point(|w| *w < lo))
        as i64
}

fn max_walls(robots: &[i64],
        distance: &[i64],
        walls: &[i64]) -> i64 {
    if robots.len() != distance.len()
        || robots.is_empty()
        || walls.is_empty()
    {
        return 0;
    }
    let mut pairs: Vec<(i64, i64)> = robots
        .iter()
        .zip(distance.iter())
        .map(|(p, d)| (*p, (*d).max(0)))
        .collect();
    pairs.sort_unstable_by_key(|p| p.0);
    let mut sorted_walls = walls.to_vec();
    sorted_walls.sort_unstable();
    let n = pairs.len();
    let (first_pos, first_dist) = pairs[0];
    let mut first_right_hi =
        first_pos + first_dist;
    if n > 1 {
        first_right_hi =
            first_right_hi.min(pairs[1].0 - 1);
    }
    let mut dp_left = count_in_range(
        &sorted_walls,
        first_pos - first_dist, first_pos);
    let mut dp_right = count_in_range(
        &sorted_walls, first_pos,
        first_right_hi);
    for i in 1..n {
        let (pos, dist) = pairs[i];
        let (prev_pos, prev_dist) = pairs[i - 1];
        let left_lo =
            (pos - dist).max(prev_pos + 1);
        let gain_from_left = count_in_range(
            &sorted_walls, left_lo, pos);
        let prev_end =
            (prev_pos + prev_dist).min(pos - 1);
        let gain_from_right = count_in_range(
            &sorted_walls,
            left_lo.max(prev_end + 1), pos);
        let new_left = (dp_left
            + gain_from_left)
            .max(dp_right + gain_from_right);
        let mut right_hi = pos + dist;
        if i + 1 < n {
            right_hi =
                right_hi.min(pairs[i + 1].0 - 1);
        }
        let new_right = dp_left.max(dp_right)
            + count_in_range(&sorted_walls,
                pos, right_hi);
        dp_left = new_left;
        dp_right = new_right;
    }
    dp_left.max(dp_right)
}

fn next_random(state: &mut i64) -> i64 {
    *state = (*state * 1103515245 + 12345)
        % 2147483648;
    *state / 65536
}

fn main() {
    let mut state: i64 = 3661;
    let mut check: i64 = 0;
    for _case in 0..48 {
        let robot_offset =
            next_random(&mut state) % 999983;
        let mut robots: Vec<i64> = Vec::new();
        let mut distance: Vec<i64> = Vec::new();
        for i in 0..10000i64 {
            robots.push(1 + (i * 104729
                + robot_offset) % 999983);
            distance.push(1
                + next_random(&mut state) % 250);
        }
        let wall_offset =
            next_random(&mut state) % 999983;
        let mut walls: Vec<i64> = Vec::new();
        for j in 0..10000i64 {
            walls.push(1 + (j * 99991
                + wall_offset) % 999983);
        }
        let ans = max_walls(&robots,
            &distance, &walls);
        check = (check * 131 + ans)
            % 1000000007;
    }
    println!("48 cases: checksum {}", check);
}
