// LeetCode #3009: Maximum Number of Intersections on the Chart -- the
// bench twin of chart.kara: heights doubled, each segment a half-open
// coverage opening at +1 and closing at -1, the events sorted and swept.
package main

import (
	"fmt"
	"sort"
)

type event struct{ at, step int64 }

func maxIntersectionCount(y []int64) int64 {
	n := len(y)
	events := make([]event, 0, 2*(n-1))
	for i := 0; i < n-1; i++ {
		a, b := 2*y[i], 2*y[i+1]
		last := int64(0)
		if i == n-2 {
			last = 1
		}
		if a < b {
			events = append(events, event{a, 1}, event{b + last, -1})
		} else {
			events = append(events, event{b + 1 - last, 1}, event{a + 1, -1})
		}
	}
	sort.Slice(events, func(p, q int) bool {
		if events[p].at != events[q].at {
			return events[p].at < events[q].at
		}
		return events[p].step < events[q].step
	})
	running, best := int64(0), int64(0)
	for _, e := range events {
		running += e.step
		if running > best {
			best = running
		}
	}
	return best
}

var seed int64 = 3009

func nextRandom() int64 {
	seed = (seed*1103515245 + 12345) % 2147483648
	return seed / 65536
}

func main() {
	count, n, rounds := 20, 100000, int64(3)
	tops := []int64{10, 1000, 1000000000}
	charts := make([][]int64, 0, count)
	for c := 0; c < count; c++ {
		y := make([]int64, 0, n)
		for len(y) < n {
			hi := nextRandom()
			lo := nextRandom()
			h := 1 + (hi*65536+lo)%tops[c%3]
			if len(y) == 0 || y[len(y)-1] != h {
				y = append(y, h)
			}
		}
		charts = append(charts, y)
	}
	check := int64(0)
	for round := int64(0); round < rounds; round++ {
		for _, y := range charts {
			check = (check*31 + maxIntersectionCount(y) + round) % 1000000007
		}
	}
	fmt.Printf("%d charts of %d points, %d rounds: checksum %d\n", count, n, rounds, check)
}
