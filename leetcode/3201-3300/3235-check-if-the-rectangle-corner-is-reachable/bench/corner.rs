// LeetCode #3235 -- the corners are cut off from each other exactly
// when a chain of touching circles joins the left or top side to the
// right or bottom side, or a circle covers a corner. Union-find over
// the circles with two extra nodes for the two pairs of sides; two
// circles join when they meet at a point inside the rectangle, tested
// at the point on the segment between their centres weighted by the
// radii. O(n^2 a(n))

fn covers(x: i64, y: i64, r: i64, px: i64, py: i64) -> bool {
    (x - px) * (x - px) + (y - py) * (y - py) <= r * r
}

fn find(parent: &mut [usize], a: usize) -> usize {
    let mut a = a;
    while parent[a] != a {
        parent[a] = parent[parent[a]];
        a = parent[a];
    }
    a
}

fn join(parent: &mut [usize], a: usize, b: usize) {
    let ra = find(parent, a);
    let rb = find(parent, b);
    parent[ra] = rb;
}

fn can_reach_corner(x_corner: i64, y_corner: i64, circles: &[[i64; 3]]) -> bool {
    let n = circles.len();
    // n stands for the left and top sides, n + 1 for the right and bottom
    let mut parent: Vec<usize> = (0..n + 2).collect();
    for i in 0..n {
        let [x, y, r] = circles[i];
        if covers(x, y, r, 0, 0) || covers(x, y, r, x_corner, y_corner) {
            return false;
        }
        if (x <= x_corner && (y - y_corner).abs() <= r) || (y <= y_corner && x <= r) || (y > y_corner && covers(x, y, r, 0, y_corner)) {
            join(&mut parent, i, n);
        }
        if (y <= y_corner && (x - x_corner).abs() <= r) || (x <= x_corner && y <= r) || (x > x_corner && covers(x, y, r, x_corner, 0)) {
            join(&mut parent, i, n + 1);
        }
        for j in 0..i {
            let [a, b, s] = circles[j];
            let meet = (x - a) * (x - a) + (y - b) * (y - b) <= (r + s) * (r + s);
            if meet && x * s + a * r < (r + s) * x_corner && y * s + b * r < (r + s) * y_corner {
                join(&mut parent, i, j);
            }
        }
    }
    find(&mut parent, n) != find(&mut parent, n + 1)
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn wide(seed: &mut i64) -> i64 {
    let high = next_random(seed);
    high * 32768 + next_random(seed)
}

fn main() {
    // 40 rectangles of 5 * 10^8 to 10^9 a side, each holding 1000
    // circles, the constraints' most, of radius up to a 40th of the
    // shorter side; a circle over a corner is drawn again. All are drawn
    // before any is answered
    let mut seed = 3235i64;
    let mut cases: Vec<(i64, i64, Vec<[i64; 3]>)> = Vec::new();
    for _ in 0..40 {
        let x_corner = 500000000 + wide(&mut seed) % 500000001;
        let y_corner = 500000000 + wide(&mut seed) % 500000001;
        let mut circles: Vec<[i64; 3]> = Vec::new();
        while circles.len() < 1000 {
            let x = 1 + wide(&mut seed) % x_corner;
            let y = 1 + wide(&mut seed) % y_corner;
            let r = 1 + wide(&mut seed) % (x_corner.min(y_corner) / 40);
            if !covers(x, y, r, 0, 0) && !covers(x, y, r, x_corner, y_corner) {
                circles.push([x, y, r]);
            }
        }
        cases.push((x_corner, y_corner, circles));
    }
    let mut reachable = 0;
    let mut check = 0i64;
    for (x_corner, y_corner, circles) in &cases {
        let found = can_reach_corner(*x_corner, *y_corner, circles);
        if found {
            reachable += 1;
        }
        check = (check * 31 + if found { x_corner % 1000003 } else { y_corner % 1000003 }) % 1000000007;
    }
    println!("40 rectangles of 1000 circles: reachable {}, checksum {}", reachable, check);
}
