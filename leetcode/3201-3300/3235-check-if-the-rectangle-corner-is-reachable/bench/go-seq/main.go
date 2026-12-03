// LeetCode #3235 -- the corners are cut off from each other exactly
// when a chain of touching circles joins the left or top side to the
// right or bottom side, or a circle covers a corner. Union-find over
// the circles with two extra nodes for the two pairs of sides; two
// circles join when they meet at a point inside the rectangle, tested
// at the point on the segment between their centres weighted by the
// radii. O(n^2 a(n))
package main

import "fmt"

func covers(x, y, r, px, py int64) bool {
	return (x-px)*(x-px)+(y-py)*(y-py) <= r*r
}

func find(parent []int, a int) int {
	for parent[a] != a {
		parent[a] = parent[parent[a]]
		a = parent[a]
	}
	return a
}

func join(parent []int, a, b int) {
	ra := find(parent, a)
	rb := find(parent, b)
	parent[ra] = rb
}

func absolute(v int64) int64 {
	if v < 0 {
		return -v
	}
	return v
}

func canReachCorner(xCorner, yCorner int64, circles [][3]int64) bool {
	n := len(circles)
	// n stands for the left and top sides, n + 1 for the right and bottom
	parent := make([]int, n+2)
	for i := range parent {
		parent[i] = i
	}
	for i := 0; i < n; i++ {
		x, y, r := circles[i][0], circles[i][1], circles[i][2]
		if covers(x, y, r, 0, 0) || covers(x, y, r, xCorner, yCorner) {
			return false
		}
		if (x <= xCorner && absolute(y-yCorner) <= r) || (y <= yCorner && x <= r) || (y > yCorner && covers(x, y, r, 0, yCorner)) {
			join(parent, i, n)
		}
		if (y <= yCorner && absolute(x-xCorner) <= r) || (x <= xCorner && y <= r) || (x > xCorner && covers(x, y, r, xCorner, 0)) {
			join(parent, i, n+1)
		}
		for j := 0; j < i; j++ {
			a, b, s := circles[j][0], circles[j][1], circles[j][2]
			meet := (x-a)*(x-a)+(y-b)*(y-b) <= (r+s)*(r+s)
			if meet && x*s+a*r < (r+s)*xCorner && y*s+b*r < (r+s)*yCorner {
				join(parent, i, j)
			}
		}
	}
	return find(parent, n) != find(parent, n+1)
}

func nextRandom(seed *int64) int64 {
	*seed = (*seed*1103515245 + 12345) % 2147483648
	return *seed / 65536
}

func wide(seed *int64) int64 {
	high := nextRandom(seed)
	return high*32768 + nextRandom(seed)
}

type rectangle struct {
	xCorner, yCorner int64
	circles          [][3]int64
}

func main() {
	// 40 rectangles of 5 * 10^8 to 10^9 a side, each holding 1000
	// circles, the constraints' most, of radius up to a 40th of the
	// shorter side; a circle over a corner is drawn again. All are drawn
	// before any is answered
	seed := int64(3235)
	cases := []rectangle{}
	for t := 0; t < 40; t++ {
		xCorner := 500000000 + wide(&seed)%500000001
		yCorner := 500000000 + wide(&seed)%500000001
		circles := [][3]int64{}
		for len(circles) < 1000 {
			x := 1 + wide(&seed)%xCorner
			y := 1 + wide(&seed)%yCorner
			r := 1 + wide(&seed)%(min(xCorner, yCorner)/40)
			if !covers(x, y, r, 0, 0) && !covers(x, y, r, xCorner, yCorner) {
				circles = append(circles, [3]int64{x, y, r})
			}
		}
		cases = append(cases, rectangle{xCorner, yCorner, circles})
	}
	reachable := 0
	check := int64(0)
	for _, c := range cases {
		found := canReachCorner(c.xCorner, c.yCorner, c.circles)
		if found {
			reachable++
			check = (check*31 + c.xCorner%1000003) % 1000000007
		} else {
			check = (check*31 + c.yCorner%1000003) % 1000000007
		}
	}
	fmt.Printf("40 rectangles of 1000 circles: reachable %d, checksum %d\n", reachable, check)
}
