// LeetCode #3454 bench -- Go: the star arm (sweep line over
// y-events, segment tree over compressed x-coordinates for the
// union width, exact piecewise interpolation) on 500 random
// cases from the LCG: 800..1200 squares each, x and y in
// 0..999, side in 1..200. The checksum folds in each answer
// rounded to five decimals, scaled by 10^5.
package main

import (
	"fmt"
	"sort"
)

func segUpdate(cnt, cov, xs []int64, node, l, r, ql, qr, delta int64) {
	if ql <= l && r <= qr {
		cnt[node] += delta
	} else {
		mid := (l + r) / 2
		if ql < mid {
			segUpdate(cnt, cov, xs, node*2, l, mid, ql, qr, delta)
		}
		if qr > mid {
			segUpdate(cnt, cov, xs, node*2+1, mid, r, ql, qr, delta)
		}
	}
	if cnt[node] > 0 {
		cov[node] = xs[r] - xs[l]
	} else if r-l == 1 {
		cov[node] = 0
	} else {
		cov[node] = cov[node*2] + cov[node*2+1]
	}
}

func xIndex(xs []int64, x int64) int64 {
	var lo int64
	hi := int64(len(xs)) - 1
	for lo < hi {
		mid := (lo + hi) / 2
		if xs[mid] < x {
			lo = mid + 1
		} else {
			hi = mid
		}
	}
	return lo
}

func separateSquaresII(squares [][3]int64) float64 {
	var xs []int64
	for _, sq := range squares {
		xs = append(xs, sq[0], sq[0]+sq[2])
	}
	sort.Slice(xs, func(a, b int) bool { return xs[a] < xs[b] })
	deduped := xs[:0]
	for _, x := range xs {
		if len(deduped) == 0 || deduped[len(deduped)-1] != x {
			deduped = append(deduped, x)
		}
	}
	xs = deduped
	// events: (y, x1 index, x2 index, delta), sorted by height
	type event struct{ y, x1, x2, delta int64 }
	var events []event
	for _, sq := range squares {
		x1 := xIndex(xs, sq[0])
		x2 := xIndex(xs, sq[0]+sq[2])
		events = append(events, event{sq[1], x1, x2, 1})
		events = append(events, event{sq[1] + sq[2], x1, x2, -1})
	}
	sort.Slice(events, func(a, b int) bool {
		if events[a].y != events[b].y {
			return events[a].y < events[b].y
		}
		if events[a].x1 != events[b].x1 {
			return events[a].x1 < events[b].x1
		}
		if events[a].x2 != events[b].x2 {
			return events[a].x2 < events[b].x2
		}
		return events[a].delta < events[b].delta
	})
	m := int64(len(xs)) - 1
	cnt := make([]int64, 4*m+4)
	cov := make([]int64, 4*m+4)
	// slabs: (bottom, top, union width) with constant width
	type slab struct{ y0, y1, width int64 }
	var slabs []slab
	var total float64
	i := 0
	for i < len(events) {
		y := events[i].y
		for i < len(events) && events[i].y == y {
			segUpdate(cnt, cov, xs, 1, 0, m,
				events[i].x1, events[i].x2, events[i].delta)
			i++
		}
		if i < len(events) {
			width := cov[1]
			nextY := events[i].y
			if width > 0 && nextY > y {
				slabs = append(slabs, slab{y, nextY, width})
				total += float64(width) * float64(nextY-y)
			}
		}
	}
	target := total / 2.0
	var seen float64
	for _, s := range slabs {
		area := float64(s.width) * float64(s.y1-s.y0)
		if seen+area >= target {
			return float64(s.y0) + (target-seen)/float64(s.width)
		}
		seen += area
	}
	return 0.0
}

func nextRandom(seed *int64) int64 {
	*seed = (*seed*1103515245 + 12345) % 2147483648
	return *seed / 65536
}

func main() {
	var seed int64 = 3454
	var check int64
	for c := 0; c < 500; c++ {
		n := 800 + nextRandom(&seed)%401
		squares := make([][3]int64, 0, n)
		for v := int64(0); v < n; v++ {
			x := nextRandom(&seed) % 1000
			y := nextRandom(&seed) % 1000
			l := 1 + nextRandom(&seed)%200
			squares = append(squares, [3]int64{x, y, l})
		}
		ans := separateSquaresII(squares)
		check = (check*131 + int64(ans*100000.0+0.5)) % 1000000007
	}
	fmt.Printf("500 random cases: checksum %d\n", check)
}
