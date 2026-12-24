// LeetCode #1924 bench -- Go: the star arm (deterministic
// incremental minimum enclosing circle) on 2000 rounds of 2000
// points with coordinates 0..1000 from the LCG, same formulas in
// the same order as the Kara arm. Untested locally (no Go
// toolchain in the authoring environment).
package main

import (
	"fmt"
	"math"
)

type circle struct{ x, y, r float64 }

func dist(px, py, cx, cy float64) float64 {
	dx := px - cx
	dy := py - cy
	return math.Sqrt(dx*dx + dy*dy)
}

func pairCircle(ax, ay, bx, by float64) circle {
	cx := (ax + bx) / 2.0
	cy := (ay + by) / 2.0
	r := dist(ax, ay, bx, by) / 2.0
	return circle{cx, cy, r}
}

func circumCircle(ax, ay, bx, by, px, py float64) circle {
	d := 2.0 * (ax*(by-py) + bx*(py-ay) + px*(ay-by))
	if math.Abs(d) < 0.000000000001 {
		return circle{0.0, 0.0, -1.0}
	}
	a2 := ax*ax + ay*ay
	b2 := bx*bx + by*by
	p2 := px*px + py*py
	cx := (a2*(by-py) + b2*(py-ay) + p2*(ay-by)) / d
	cy := (a2*(px-bx) + b2*(ax-px) + p2*(bx-ax)) / d
	r := dist(ax, ay, cx, cy)
	return circle{cx, cy, r}
}

func circle3(ax, ay, bx, by, px, py float64, trees [][2]float64, upto int) circle {
	circ := circumCircle(ax, ay, bx, by, px, py)
	ab2 := (ax-bx)*(ax-bx) + (ay-by)*(ay-by)
	ap2 := (ax-px)*(ax-px) + (ay-py)*(ay-py)
	bp2 := (bx-px)*(bx-px) + (by-py)*(by-py)
	obtuse := bp2 > ab2+ap2+0.000000000001 ||
		ap2 > ab2+bp2+0.000000000001 ||
		ab2 > ap2+bp2+0.000000000001
	if circ.r >= 0.0 && !obtuse {
		return circ
	}
	best := circle{0.0, 0.0, -1.0}
	cand1 := pairCircle(ax, ay, bx, by)
	if dist(px, py, cand1.x, cand1.y) <= cand1.r+0.000000001 &&
		(best.r < 0.0 || cand1.r < best.r) {
		best = cand1
	}
	cand2 := pairCircle(ax, ay, px, py)
	if dist(bx, by, cand2.x, cand2.y) <= cand2.r+0.000000001 &&
		(best.r < 0.0 || cand2.r < best.r) {
		best = cand2
	}
	cand3 := pairCircle(bx, by, px, py)
	if dist(ax, ay, cand3.x, cand3.y) <= cand3.r+0.000000001 &&
		(best.r < 0.0 || cand3.r < best.r) {
		best = cand3
	}
	if circ.r < 0.0 {
		return best
	}
	for q := 0; q < upto; q++ {
		if dist(trees[q][0], trees[q][1], best.x, best.y) > best.r+0.000000001 {
			return circ
		}
	}
	return best
}

func erectFenceII(trees [][2]float64) circle {
	if len(trees) == 0 {
		return circle{0.0, 0.0, 0.0}
	}
	cx := 0.0
	cy := 0.0
	r := 0.0
	for i := range trees {
		pi := trees[i]
		if dist(pi[0], pi[1], cx, cy) <= r+0.000000001 {
			continue
		}
		cx = pi[0]
		cy = pi[1]
		r = 0.0
		for j := 0; j < i; j++ {
			pj := trees[j]
			if dist(pj[0], pj[1], cx, cy) <= r+0.000000001 {
				continue
			}
			pair := pairCircle(pi[0], pi[1], pj[0], pj[1])
			cx = pair.x
			cy = pair.y
			r = pair.r
			for k := 0; k < j; k++ {
				pk := trees[k]
				if dist(pk[0], pk[1], cx, cy) <= r+0.000000001 {
					continue
				}
				c := circle3(pi[0], pi[1], pj[0], pj[1], pk[0], pk[1], trees, j)
				cx = c.x
				cy = c.y
				r = c.r
			}
		}
	}
	return circle{cx, cy, r}
}

func main() {
	var seed int64 = 1924
	var check int64
	for round := 0; round < 2000; round++ {
		trees := make([][2]float64, 2000)
		for i := range trees {
			seed = (seed*1103515245 + 12345) % 2147483648
			x := float64((seed / 65536) % 1001)
			seed = (seed*1103515245 + 12345) % 2147483648
			y := float64((seed / 65536) % 1001)
			trees[i] = [2]float64{x, y}
		}
		c := erectFenceII(trees)
		for _, v := range [3]float64{c.x, c.y, c.r} {
			check = (check*131 + int64(v*1000.0+0.5) + 100000) % 1000000007
		}
	}
	fmt.Printf("2000 rounds of 2000 points: checksum %d\n", check)
}
