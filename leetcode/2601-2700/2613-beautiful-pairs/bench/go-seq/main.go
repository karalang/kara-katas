// LeetCode #2613 bench -- Go: the star arm, divide and
// conquer closest pair in rotated coordinates
// u = x + y, v = x - y, where Manhattan distance is
// max(|du|, |dv|). Points are sorted by u and split in
// half; a cross pair that could match or beat the best
// distance has both points within that distance of the
// dividing line in u and of each other in v, so the
// strip around the line needs each point checked only
// against the few following it in v; the recursion
// leaves each segment sorted by v, merged through an
// auxiliary array, so the strip is in v order without
// re-sorting.
// Pruning is <= against the current best, never <, and
// the answer key is the whole (distance, i, j), so a
// tying pair with smaller indices still wins.
// Duplicated points are settled by a scan of the sorted
// order first. O(n log n).
//
// Workload: 10 cases of 16384 points each, a 128x128
// lattice with spacing 64 jittered by 0..31 in both
// coordinates from the LCG, then shuffled. Generation
// is inside the timed region for every implementation.

package main

import (
	"fmt"
	"sort"
)

type point struct {
	x, y, idx int64
}

type best struct {
	dist, i, j int64
}

func abs64(v int64) int64 {
	if v < 0 {
		return -v
	}
	return v
}

func consider(b *best, p, q point) {
	d := abs64(p.x-q.x) + abs64(p.y-q.y)
	a, c := p.idx, q.idx
	if c < a {
		a, c = c, a
	}
	if d < b.dist ||
		(d == b.dist &&
			(a < b.i || (a == b.i && c < b.j))) {
		b.dist = d
		b.i = a
		b.j = c
	}
}

func uOf(p point) int64 { return p.x + p.y }
func vOf(p point) int64 { return p.x - p.y }

func duplicatePair(points []point) (best, bool) {
	var found best
	ok := false
	start := 0
	for start < len(points) {
		end := start + 1
		for end < len(points) &&
			points[end].x == points[start].x &&
			points[end].y == points[start].y {
			end++
		}
		if end-start >= 2 {
			cand := best{0, points[start].idx,
				points[start+1].idx}
			if !ok || cand.i < found.i ||
				(cand.i == found.i &&
					cand.j < found.j) {
				found = cand
				ok = true
			}
		}
		start = end
	}
	return found, ok
}


func vBefore(p, q point) bool {
	if vOf(p) != vOf(q) {
		return vOf(p) < vOf(q)
	}
	if uOf(p) != uOf(q) {
		return uOf(p) < uOf(q)
	}
	return p.idx < q.idx
}

// points[lo:hi] enters sorted by u, leaves sorted by v.
func closest(points, aux []point, lo, hi int, b *best) {
	if hi-lo <= 3 {
		for a := lo; a < hi; a++ {
			for c := a + 1; c < hi; c++ {
				consider(b, points[a], points[c])
			}
		}
		for a := lo + 1; a < hi; a++ {
			key := points[a]
			c := a
			for c > lo && vBefore(key, points[c-1]) {
				points[c] = points[c-1]
				c--
			}
			points[c] = key
		}
		return
	}
	mid := (lo + hi) / 2
	line := uOf(points[mid])
	closest(points, aux, lo, mid, b)
	closest(points, aux, mid, hi, b)
	i, j, k := lo, mid, lo
	for i < mid && j < hi {
		if vBefore(points[j], points[i]) {
			aux[k] = points[j]
			j++
		} else {
			aux[k] = points[i]
			i++
		}
		k++
	}
	for i < mid {
		aux[k] = points[i]
		i++
		k++
	}
	for j < hi {
		aux[k] = points[j]
		j++
		k++
	}
	copy(points[lo:hi], aux[lo:hi])
	var strip []point
	for t := lo; t < hi; t++ {
		if abs64(uOf(points[t])-line) <= b.dist {
			strip = append(strip, points[t])
		}
	}
	for a := 0; a < len(strip); a++ {
		c := a + 1
		for c < len(strip) &&
			vOf(strip[c])-vOf(strip[a]) <= b.dist {
			consider(b, strip[a], strip[c])
			c++
		}
	}
}

func beautifulPair(nums1, nums2 []int64) (int64, int64) {
	points := make([]point, len(nums1))
	for i := range nums1 {
		points[i] = point{nums1[i], nums2[i], int64(i)}
	}
	sort.Slice(points, func(a, c int) bool {
		if uOf(points[a]) != uOf(points[c]) {
			return uOf(points[a]) < uOf(points[c])
		}
		if vOf(points[a]) != vOf(points[c]) {
			return vOf(points[a]) < vOf(points[c])
		}
		return points[a].idx < points[c].idx
	})
	if dup, ok := duplicatePair(points); ok {
		return dup.i, dup.j
	}
	b := best{1 << 62, 0, 0}
	aux := make([]point, len(points))
	closest(points, aux, 0, len(points), &b)
	return b.i, b.j
}

func nextRandom(seed *int64) int64 {
	*seed = (*seed*1103515245 + 12345) % 2147483648
	return *seed / 65536
}

func fold(check, value int64) int64 {
	return (check*131 + value + 1) % 1000000007
}

func main() {
	seed := int64(2613)
	var check int64
	for tc := 0; tc < 10; tc++ {
		var nums1, nums2 []int64
		for a := int64(0); a < 128; a++ {
			for b := int64(0); b < 128; b++ {
				nums1 = append(nums1,
					a*64+nextRandom(&seed)%32)
				nums2 = append(nums2,
					b*64+nextRandom(&seed)%32)
			}
		}
		for i := len(nums1) - 1; i > 0; i-- {
			j := int(nextRandom(&seed) % int64(i+1))
			nums1[i], nums1[j] = nums1[j], nums1[i]
			nums2[i], nums2[j] = nums2[j], nums2[i]
		}
		ai, aj := beautifulPair(nums1, nums2)
		d := abs64(nums1[ai]-nums1[aj]) +
			abs64(nums2[ai]-nums2[aj])
		check = fold(check, ai)
		check = fold(check, aj)
		check = fold(check, d)
	}
	fmt.Printf("10 jittered-lattice cases: checksum %d\n",
		check)
}
