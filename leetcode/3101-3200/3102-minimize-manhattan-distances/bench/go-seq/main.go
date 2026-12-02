// LeetCode #3102 bench -- the ★ arm's mirror: turned 45 degrees, only the
// four extremes of x + y and x - y are worth removing; each such
// removal's spreads measured again over the rest.
package main

import (
	"fmt"
	"math"
)

func spreadWithout(points [][]int64, skip int) int64 {
	sumLow, sumHigh := int64(math.MaxInt64), int64(math.MinInt64)
	diffLow, diffHigh := int64(math.MaxInt64), int64(math.MinInt64)
	for i, p := range points {
		if i == skip {
			continue
		}
		s, d := p[0]+p[1], p[0]-p[1]
		sumLow = min(sumLow, s)
		sumHigh = max(sumHigh, s)
		diffLow = min(diffLow, d)
		diffHigh = max(diffHigh, d)
	}
	return max(sumHigh-sumLow, diffHigh-diffLow)
}

func minimumDistance(points [][]int64) int64 {
	sum := func(i int) int64 { return points[i][0] + points[i][1] }
	diff := func(i int) int64 { return points[i][0] - points[i][1] }
	// the first least, and the last greatest, as min_by_key and max_by_key
	sumMin, sumMax, diffMin, diffMax := 0, 0, 0, 0
	for i := 1; i < len(points); i++ {
		if sum(i) < sum(sumMin) {
			sumMin = i
		}
		if sum(i) >= sum(sumMax) {
			sumMax = i
		}
		if diff(i) < diff(diffMin) {
			diffMin = i
		}
		if diff(i) >= diff(diffMax) {
			diffMax = i
		}
	}
	best := int64(math.MaxInt64)
	for _, c := range []int{sumMin, sumMax, diffMin, diffMax} {
		best = min(best, spreadWithout(points, c))
	}
	return best
}

var seed int64 = 3102

func nextRandom() int64 {
	seed = (seed*1103515245 + 12345) % 2147483648
	return seed / 65536
}

func coordinate(limit int64) int64 {
	high := nextRandom()
	low := nextRandom()
	return 1 + (high*32768+low)%limit
}

func main() {
	count, size := 20, 100000
	cases := make([][][]int64, 0, count)
	for c := 0; c < count; c++ {
		points := make([][]int64, 0, size)
		for j := 0; j < size; j++ {
			x := coordinate(100000000)
			y := coordinate(100000000)
			points = append(points, []int64{x, y})
		}
		cases = append(cases, points)
	}
	check := int64(0)
	for _, points := range cases {
		check = (check*31 + minimumDistance(points)) % 1000000007
	}
	fmt.Printf("%d sets of %d points: checksum %d\n", count, size, check)
}
